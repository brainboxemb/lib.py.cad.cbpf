---
title: "Components"
---


## Reference {#modeling-api}

Snapshot: **step0131**

Qualified source: `60572962901f700b1a7559ec618496e09c523464`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Components — Standalone calls

#### Assembly {#components-assembly}

**Constructor** — Author a named assembly of independent component occurrences.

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

**Returns:** Assembly. Named assembly owner.

**Behavior and limitations**

Collect only component occurrences and nested assemblies in a named owner. No implicit material union or mechanical joint is created. Named assemblies use existing component placement and linked-copy behavior. Adding sibling components or assemblies produces an unnamed selection; addition chains do not introduce a native folder for each operator. Name a reusable assembly through an explicit scope or the assembly decorator before moving or copying the whole group.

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

{{< forge-example-link "dev" "examples/assembly_context/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.assembly/1.json)

#### assembly {#components-assembly-decorator}

**Decorator** — Declare a reusable named assembly factory.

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

Decorate a class with build() that authors local component occurrences. Return None, a single local member, or the complete local composition. The named assembly is a reusable hierarchy boundary. It can contain other named assemblies, and it does not create mechanical joints automatically. Explicit selected local and imported factories share component parameter binding; child defaults stay fixed unless explicitly published. The callable factory also exposes instance() for reusable definitions and immutable with_material()/with_appearance() variants. Each instance starts at identity; copy() retains its source pose. Reuse is local to the authored owner. Presentation defaults do not override independently owned child geometry.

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

{{< forge-example-link "dev" "examples/assembly_decorator/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.assembly-decorator/1.json)

#### Component {#components-component}

**Constructor** — Author independent solids in a named component.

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
| material | MaterialIR &#124; None | — | None | Optional immutable Material value.  |
| appearance | str &#124; None | — | None | Optional explicit RGB default.  |

**Returns:** Component. The authored component definition.

**Behavior and limitations**

Collect local solids and child components without implicit Boolean union. Independent native sheet roots may coexist with ordinary solids in one component; each sheet retains its own rule, history and flat pattern. One initial occurrence is created at identity placement. The optional occurrence_name is a semantic label; grounding is deferred. Optional material and appearance are defaults for directly owned final bodies.

**Complete examples**

**Component context**

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

{{< forge-example-link "dev" "examples/component_context/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.component/1.json)

#### ComponentProperties {#components-component-properties}

**Constructor** — Group reusable component authoring properties.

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

Immutable complete profile. Declare properties = ComponentProperties() on a decorated model class to opt in. Factory with_properties(profile) replaces all fields; with_material, with_appearance and with_compensation each replace one. Material and appearance retain existing presentation semantics; compensation only affects dimensions explicitly adjusted by the author. No implicit child inheritance or new native parameter.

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

{{< forge-example-link "dev" "examples/component_properties/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_properties/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_properties/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_properties/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.component-properties/1.json)

#### component {#components-decorator}

**Decorator** — Declare a class as a component factory.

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

Decorate a class with build(). Calling the decorated class authors a fresh Component. Return None for independent roots or the single locally authored final Shape. An explicitly selected model = Plate(...) root exposes reachable public numeric constructor arguments or plain class fields, including when Plate is imported using from module import Plate or import module followed by model = module.Plate() (including import aliases). The same root binding applies through with_material and with_appearance chains. Helper and child calls outside the selected root keep numeric inputs fixed; existing symbolic inputs stay symbolic. Inherited class fields are resolved without changing the class. Explicit Parameter inputs can publish independent child dimensions. Ordinary Python Enum members are create-time choices, including IntEnum. Defaults, overrides and constructors preserve member identity. Only the selected branch authors features; no native enum parameter is created. Optional decorator name sets the definition name; invocation name sets the occurrence label. The decorated callable also exposes instance(), with_material(Material), and with_appearance(color). Repeated instance() calls with compatible arguments and presentation in one authoring owner share one definition; every fresh occurrence starts at identity. copy() instead inherits the source pose. Ordinary Part() calls remain independent definitions. Literal types, defaults, immutable tuples, enums and symbolic binding identities are significant; mutable/custom arguments and variadic constructors are not reusable instance inputs. Explicit model = Part.instance(...) (also imported or variant roots) retains editable parameter binding. A selected standalone editable root is authored independently of any earlier fixed instance. Declare properties = ComponentProperties() on a model class to opt in to reusable property profiles. Read self.properties.compensation in build() and explicitly apply grow or shrink. Factory with_properties(profile) replaces the entire profile; with_compensation(policy) changes only the correction. Other with_* methods preserve remaining fields. No implicit geometry changes, child inheritance or additional native parameter. The selected profile is bound after __init__ and before build(). A local property variant assigned to model or called as a direct factory chain retains standalone root parameter binding. A non-opted-in model may use grouped presentation but cannot select a nonzero compensation policy. Factory presentation methods return new callable variants without building geometry or mutating the original. Factory colors accept opaque #RRGGBB and Red/Blue (case-insensitive). Completed Component methods retain their original pre-exposure behavior. Separate presentation variants are separate definitions.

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

{{< forge-example-link "dev" "examples/component_decorator/model.py" >}}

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

{{< forge-example-link "dev" "examples/component_parameter_model/model.py" >}}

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.decorator/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.decorator/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.decorator/3.json)

#### DrawingDimension {#components-drawing-dimension}

**Constructor** — Describe a dimension on a drawing without changing the model.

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
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or leave the native choice (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the native measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Construct an immutable drawing dimension presentation value.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-dimension/1.json)

#### DrawingNote {#components-drawing-note}

**Constructor** — Place text on a drawing sheet.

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

Construct an immutable drawing note presentation value.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-note/1.json)

#### DrawingRevision {#components-drawing-revision}

**Constructor** — Describe a revision row for a drawing.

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

Construct an immutable drawing revision presentation value.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-revision/1.json)

#### DrawingView {#components-drawing-view}

**Constructor** — Set the position, scale and appearance of a drawing view.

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

Construct an immutable drawing view presentation value.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-view/1.json)

#### Material {#components-material}

**Function** — Create an immutable physical material definition.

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
| name | str | — | Required | Design-owned material name.  |
| density_g_cm3 | float | — | Required | Density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB default.  |

**Returns:** MaterialIR. Immutable material value for reuse by component definitions.

**Behavior and limitations**

Create a reusable design-owned material value without publishing a CAD parameter or creating native geometry. Use a distinct authored name, not the name of a built-in native material.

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

{{< forge-example-link "dev" "examples/component_presentation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.material/1.json)

### Components — Methods and operators

#### Component.align {#components-align-component}

**Method** — Align parallel occurrence datums without a joint.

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

**Returns:** Component. The same placed occurrence handle.

**Behavior and limitations**

Translate the receiving occurrence only along the target normal. Retain its orientation and tangential coordinates. The child datum must belong to this exact receiving root, and the support must be another root in the active owner. A nested named group can expose a member datum using child().datum(). Editable translation uses the bounded first-placement contract.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.align-component/1.json)

#### Occurrence.align {#components-align-occurrence}

**Method** — Align parallel occurrence datums without a joint.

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

**Returns:** Occurrence. The same placed occurrence handle.

**Behavior and limitations**

Translate the receiving occurrence only along the target normal. Retain its orientation and tangential coordinates. The child datum must belong to this exact receiving root, and the support must be another root in the active owner. A nested named group can expose a member datum using child().datum(). Editable translation uses the bounded first-placement contract.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.align-occurrence/1.json)

#### Component.at {#components-at-component}

**Method** — Set the absolute origin; preserve orientation unless explicitly supplied.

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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same placement handle.

**Behavior and limitations**

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.at-component/1.json)

#### Occurrence.at {#components-at-occurrence}

**Method** — Set the absolute origin; preserve orientation unless explicitly supplied.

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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same placement handle.

**Behavior and limitations**

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.at-occurrence/1.json)

#### Component.attach {#components-attach-component}

**Method** — Attach to a stationary sibling with a persistent revolute joint.

**Usage**

Create the original native hinge relationship.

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
| kind | str | — | Required | Explicit revolute kind.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional ordered angular limits.  |
| flip | bool | — | False | Override native mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Component. The same moving occurrence handle.

**Behavior and limitations**

Use fixed local AnchorFrame values or named frames supplied by a component's anchors() method. The parent stays fixed; the receiver moves natively. Currently only explicit kind="revolute" is supported. Joint chains, copying attached assemblies, symbolic frames, topology references and explicit child placements are deferred. align and on remain geometric placement.

**Complete examples**

**Native Hinge**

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

{{< forge-example-link "dev" "examples/hinge/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_hinge/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.attach-component/1.json)

#### Occurrence.attach {#components-attach-occurrence}

**Method** — Attach to a stationary sibling with a persistent revolute joint.

**Usage**

Create the original native hinge relationship.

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
| kind | str | — | Required | Explicit revolute kind.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional ordered angular limits.  |
| flip | bool | — | False | Override native mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Occurrence. The same moving occurrence handle.

**Behavior and limitations**

Use fixed local AnchorFrame values or named frames supplied by a component's anchors() method. The parent stays fixed; the receiver moves natively. Currently only explicit kind="revolute" is supported. Joint chains, copying attached assemblies, symbolic frames, topology references and explicit child placements are deferred. align and on remain geometric placement.

**Complete examples**

**Linked native Hinge**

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

{{< forge-example-link "dev" "examples/hinge_linked/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge_linked/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge_linked/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/hinge_linked/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_hinge_linked/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.attach-occurrence/1.json)

#### Component.child {#components-child-component}

**Method** — Select one direct child occurrence by semantic name.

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

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.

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

{{< forge-example-link "dev" "examples/nested_components/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.child-component/1.json)

#### Occurrence.child {#components-child-occurrence}

**Method** — Select one direct child occurrence by semantic name.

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

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.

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

{{< forge-example-link "dev" "examples/nested_components/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.child-occurrence/1.json)

#### ChildReference.child {#components-child-reference}

**Method** — Select one direct child occurrence by semantic name.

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

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.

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

{{< forge-example-link "dev" "examples/nested_components/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.child-reference/1.json)

#### Composition {#components-compose}

**Operator** — Compose independent sibling occurrences without a Boolean or joint.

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

**Returns:** Assembly. Unnamed assembly selection, not a native group or joint.

**Behavior and limitations**

Component, Occurrence and named Assembly members may be composed in their common owner. A chain of unnamed sums stays flat; named assembly boundaries remain nested. Authored copy and placement order is preserved. Raw Shapes use the separate Boolean addition operation.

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

{{< forge-example-link "dev" "examples/assembly_decorator/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.compose/1.json)

#### Component.configure {#components-configure}

**Method** — Attach native configurations to the completed final component.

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
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Exact parameter and feature handles.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Ordered row values.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox overrides.  |

**Returns:** Component. Same completed component.

**Behavior and limitations**

Configure editable parameters and named history features on a completed final component. Parameter columns can change occurrence positions. Linked occurrences share definition history; independent occurrence suppression is not supported. An independent single-Box component may be switched off and on through its named creation feature. This changes its physical geometry, not the occurrence record.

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

{{< forge-example-link "dev" "examples/configured_component/model.py" >}}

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

{{< forge-example-link "dev" "examples/configuration_position/model.py" >}}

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

{{< forge-example-link "dev" "examples/configuration_optional_components/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.configure/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.configure/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.configure/3.json)

#### Component.copy {#components-copy}

**Method** — Create a linked occurrence of the same definition.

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
| name | str &#124; None | — | None | Optional unique semantic occurrence name.  |

**Returns:** Occurrence. The new linked placement.

**Behavior and limitations**

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent. The label is not a native rename.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

{{< forge-example-link "dev" "examples/linked_copy/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.copy/1.json)

#### Occurrence.copy {#components-copy-occurrence}

**Method** — Create a linked occurrence of the same definition.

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
| name | str &#124; None | — | None | Optional unique semantic occurrence name.  |

**Returns:** Occurrence. The new linked placement.

**Behavior and limitations**

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent. The label is not a native rename.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

{{< forge-example-link "dev" "examples/linked_copy/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.copy-occurrence/1.json)

#### ChildReference.datum {#components-datum-child}

**Method** — Select a cardinal datum on one exact final body.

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
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

**Behavior and limitations**

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.datum-child/1.json)

#### Component.datum {#components-datum-component}

**Method** — Select a cardinal datum on one exact final body.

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
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

**Behavior and limitations**

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.datum-component/1.json)

#### Occurrence.datum {#components-datum-occurrence}

**Method** — Select a cardinal datum on one exact final body.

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
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

**Behavior and limitations**

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.datum-occurrence/1.json)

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
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the native measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Declare a native associative faces dimension from model-space picks.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-faces/1.json)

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
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the native measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Declare a native associative linear dimension from model-space picks.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-linear/1.json)

#### DrawingDimension.radial {#components-drawing-radial}

**Method** — Add a radius or diameter dimension to a circular edge.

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
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or leave the native choice (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the native measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Declare a native associative radial dimension from model-space picks.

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.drawing-radial/1.json)

#### Component.feature {#components-feature-component}

**Method** — Resolve one exact named cut in the component definition.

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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

**Behavior and limitations**

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.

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

{{< forge-example-link "dev" "examples/configured_component/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.feature-component/1.json)

#### Occurrence.feature {#components-feature-occurrence}

**Method** — Resolve one exact named cut in the component definition.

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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

**Behavior and limitations**

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.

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

{{< forge-example-link "dev" "examples/configured_component/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.feature-occurrence/1.json)

#### ChildReference.feature {#components-feature-reference}

**Method** — Resolve one exact named cut in the component definition.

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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

**Behavior and limitations**

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.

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

{{< forge-example-link "dev" "examples/configured_component/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.feature-reference/1.json)

#### Component.move {#components-move-component}

**Method** — Translate the same occurrence in parent axes, in mm.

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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Component. The same placement handle.

**Behavior and limitations**

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.move-component/1.json)

#### Occurrence.move {#components-move-occurrence}

**Method** — Translate the same occurrence in parent axes, in mm.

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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Occurrence. The same placement handle.

**Behavior and limitations**

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.move-occurrence/1.json)

#### Component.on {#components-on-component}

**Method** — Mate a local bottom datum geometrically without a joint.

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

**Returns:** Component. The same placed occurrence handle.

**Behavior and limitations**

Place the receiver's local bottom on the target datum, with optional offsets in the target tangent plane. A named assembly may supply an explicit member bottom datum using child=. The operation changes placement only; no native joint or material union is created. Editable translation uses the bounded first-placement contract.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.on-component/1.json)

#### Occurrence.on {#components-on-occurrence}

**Method** — Mate a local bottom datum geometrically without a joint.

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

**Returns:** Occurrence. The same placed occurrence handle.

**Behavior and limitations**

Place the receiver's local bottom on the target datum, with optional offsets in the target tangent plane. A named assembly may supply an explicit member bottom datum using child=. The operation changes placement only; no native joint or material union is created. Editable translation uses the bounded first-placement contract.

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

{{< forge-example-link "dev" "examples/assembly_alignment/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.on-occurrence/1.json)

#### Component.rotate {#components-rotate-component}

**Method** — Rotate about its own origin in parent X, Y, Z order, in degrees.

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

**Returns:** Component. The same placement handle.

**Behavior and limitations**

Rotate about its own origin in parent X, Y, Z order, in degrees. Use either a principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. The component definition remains unchanged; returns the same handle. Unlike Shape.rotate, this changes placement, not body geometry.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.rotate-component/1.json)

#### Occurrence.rotate {#components-rotate-occurrence}

**Method** — Rotate about its own origin in parent X, Y, Z order, in degrees.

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

**Returns:** Occurrence. The same placement handle.

**Behavior and limitations**

Rotate about its own origin in parent X, Y, Z order, in degrees. Use either a principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. The component definition remains unchanged; returns the same handle. Unlike Shape.rotate, this changes placement, not body geometry.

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

{{< forge-example-link "dev" "examples/occurrence_placement/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.rotate-occurrence/1.json)

#### Component.set {#components-set}

**Method** — Change existing parameters after native construction.

**Usage**

Construct at 250 mm, then change the same native input.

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

Apply one final-model batch after geometry has been constructed. Numeric values use declared units; symbolic values retain native dependencies. The source construction values remain intact.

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

{{< forge-example-link "dev" "examples/model_set_component/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/model_set_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/model_set_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/model_set_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.set/1.json)

#### Assembly.show_assembled {#components-show-assembled}

**Method** — Display the physical assembled positions again.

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

**Returns:** Assembly. The same final Assembly handle.

**Behavior and limitations**

Select assembled presentation without removing named view definitions.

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

{{< forge-example-link "dev" "examples/exploded_views/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.show-assembled/1.json)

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

**Returns:** Assembly. The same final Assembly handle.

**Behavior and limitations**

Select one declared view as the final displayed presentation. Physical assembly placements are unchanged.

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

{{< forge-example-link "dev" "examples/exploded_views/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.show-exploded/1.json)

#### Component.with_appearance {#components-with-appearance}

**Method** — Assign an explicit display color default independently of material.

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

**Returns:** Component. The same component handle.

**Behavior and limitations**

Set before exposing the definition. Explicit body appearance overrides the default color. Density and mass remain unchanged.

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

{{< forge-example-link "dev" "examples/component_presentation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.with-appearance/1.json)

#### Component.with_drawing {#components-with-drawing}

**Method** — Declare a technical drawing of a completed component or selected occurrence.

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
| template | str | — | iso-a4-part | Native sheet template identifier.  |
| sheet_name | str | — | Sheet 1 | Name of the drawing sheet.  |
| scale | str &#124; None | — | None | Default paper-to-model scale, for example 1:1.  |
| gap_mm | float | — | 20 | Gap for automatic view placement, in paper mm (0 to 1000).  |
| views | dict&#91;str, DrawingView&#93; &#124; None | — | None | Standard view names mapped to DrawingView settings.  |
| properties | dict&#91;str, str&#93; &#124; None | — | None | Drawing properties, such as project, part_number, revision or author.  |
| title_block | dict&#91;str, str &#124; None&#93; &#124; None | — | None | Title block cells mapped to text or None.  |
| title_block_style | str &#124; None | — | None | Native title block style: built-in, compact or None for the template setting.  |
| revision | DrawingRevision &#124; None | — | None | Optional DrawingRevision value.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | DrawingNote values to place on the sheet.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | DrawingDimension values identifying native model measurements.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The Component value.

**Behavior and limitations**

Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model).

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

{{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.with-drawing/1.json)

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
| scale | float &#124; None | — | None | Positive automatic scale, at most 100. Omit for native default.  |
| moves | Iterable&#91;tuple&#91;Component &#124; Occurrence &#124; ChildReference, tuple&#91;float, float, float&#93;&#93;&#93; &#124; None | — | None | Exact occurrences and nonzero fixed world XYZ offsets in mm, instead of automatic scale.  |

**Returns:** Assembly. The same final Assembly handle.

**Behavior and limitations**

Declare a native presentation view on the final assembly. Compose and copy before declaring views. Explicit moves are absolute world-space displacements relative to physical positions, not replacement transforms. Select the view-bearing assembly as model. Shared nested occurrence targets are ambiguous and rejected.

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

{{< forge-example-link "dev" "examples/exploded_views/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.with-exploded-view/1.json)

#### Component.with_material {#components-with-material}

**Method** — Assign the physical material default for directly owned final bodies.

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

**Returns:** Component. The same component handle.

**Behavior and limitations**

Set after build and before copying, placing or exposing the component. Explicit body material takes precedence. Nested definitions remain independent.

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

{{< forge-example-link "dev" "examples/component_presentation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149/current/step0131/api-examples/components.with-material/1.json)

