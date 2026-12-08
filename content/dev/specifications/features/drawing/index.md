---
title: "Technical drawings"
sidebar:
  exclude: true
excludeSearch: true
---

Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model).

Snapshot **step0124** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Technical plate drawing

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-drawing-final-target" "Final occurrence drawing intent" >}} | Drawing declarations target exact final occurrences, without modifying reusable definitions or performing native geometry or drawing creation. |
| {{< forge-anchor "spec-drawing-explicit" "Explicit creation and export" >}} | Execute geometry first. Create drawing sheets explicitly and export realized model and drawing results synchronously using one interface. Invalid or foreign results must be rejected. |
| {{< forge-anchor "spec-drawing-associative" "Native associative dimensions" >}} | Standard drawing views, notes, metadata and dimensions are native sheet records. Saved geometry edits update native dimensions without reexecuting Python model source. |
| {{< forge-anchor "spec-drawing-tangent-edges" "Explicit tangent-edge presentation" >}} | Drawing-wide and individual view tangent-edge settings may explicitly show or hide smooth face transitions. Omitted values retain native template and view inheritance. Presentation does not change model geometry. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0124**

Qualified source: `be7e40e2573c721c8b01c52f374de479cc5ca1d0`

Qualification: **passed (stale)**

### Components

#### with_drawing {#components-with-drawing}

Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model).


```python
component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence &#124; None | — | None | Exact final root occurrence.  |
| name | str &#124; None | — | None | Drawing name.  |
| template | str | — | iso-a4-part | Drawing template.  |
| sheet_name | str | — | Sheet 1 | Drawing sheet name.  |
| scale | str &#124; None | — | None | Paper to model scale.  |
| gap_mm | float | — | 20 | Drawing gap mm.  |
| views | dict&#91;str, DrawingView&#93; &#124; None | — | None | Drawing views.  |
| properties | dict&#91;str, str&#93; &#124; None | — | None | Drawing properties.  |
| title_block | dict&#91;str, str &#124; None&#93; &#124; None | — | None | Drawing title block.  |
| title_block_style | str &#124; None | — | None | Drawing title block style.  |
| revision | DrawingRevision &#124; None | — | None | Drawing revision.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | Drawing notes.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | Drawing dimensions.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The Component value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.with-drawing/1.json)

#### DrawingView {#components-drawing-view}

Construct an immutable drawing view presentation value.


```python
DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| at | XY &#124; None | — | None | Paper coordinate in millimeters.  |
| scale | str &#124; None | — | None | Paper to model scale.  |
| visual_style | str &#124; None | — | None | Drawing visual style.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for this view; None preserves inherited settings.  |

**Returns:** DrawingView. The DrawingView value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-view/1.json)

#### DrawingNote {#components-drawing-note}

Construct an immutable drawing note presentation value.


```python
DrawingNote(content, at, cap_mm=3.5, align='left')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| content | str | — | Required | Drawing content.  |
| at | XY | — | Required | Paper coordinate in millimeters.  |
| cap_mm | float | — | 3.5 | Drawing cap mm.  |
| align | str | — | left | Drawing align.  |

**Returns:** DrawingNote. The DrawingNote value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-note/1.json)

#### DrawingRevision {#components-drawing-revision}

Construct an immutable drawing revision presentation value.


```python
DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| revision | str &#124; None | — | None | Drawing revision.  |
| description | str &#124; None | — | None | Drawing description.  |
| designer | str &#124; None | — | None | Drawing designer.  |
| checker | str &#124; None | — | None | Drawing checker.  |
| date | str &#124; None | — | None | Drawing date.  |
| hidden | bool | — | False | Drawing hidden.  |

**Returns:** DrawingRevision. The DrawingRevision value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-revision/1.json)

#### DrawingDimension {#components-drawing-dimension}

Construct an immutable drawing dimension presentation value.


```python
DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| kind | str | — | Required | Drawing kind.  |
| a | XYZ &#124; None | — | None | First model-space pick.  |
| b | XYZ &#124; None | — | None | Second model-space pick.  |
| edge | XYZ &#124; None | — | None | Circular model-space edge pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| diameter | bool &#124; None | — | None | Drawing diameter.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-dimension/1.json)

#### linear {#components-drawing-linear}

Declare a native associative linear dimension from model-space picks.


```python
DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| a | XYZ | — | Required | First model-space pick.  |
| b | XYZ | — | Required | Second model-space pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-linear/1.json)

#### faces {#components-drawing-faces}

Declare a native associative faces dimension from model-space picks.


```python
DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| a | XYZ | — | Required | First model-space pick.  |
| b | XYZ | — | Required | Second model-space pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-faces/1.json)

#### radial {#components-drawing-radial}

Declare a native associative radial dimension from model-space picks.


```python
DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| edge | XYZ | — | Required | Circular model-space edge pick.  |
| diameter | bool &#124; None | — | None | Drawing diameter.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/api-examples/components.drawing-radial/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Observe drawing and occurrence identity {#bks-sc-drawing-occurrence}

Bind observed native component, occurrence, sheet and view identities in the current persistent session. Reject mismatched or stale handles.

Realizes: [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

#### solidcraft · Preserve native sheet and dimensions {#bks-sc-drawing-dimensions}

Create native standard views and associative dimensions. Save and reopen native drawings; export PDF and PNG in the same active native session.

Realizes: [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0124** · Qualification: **passed (stale)**

Qualified source: `be7e40e2573c721c8b01c52f374de479cc5ca1d0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-drawing-source-target" "Preserve final occurrence declaration" "Source integration" "ok" "1 passed" >}}

Compile explicit and implicit public drawing declarations.

**Acceptance criteria**

- Exact target identity is retained without modifying reusable definitions.

Verification ID: `VER-DRAWING-SOURCE-TARGET`

Verifies: [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target)

Owner: integration.source

Test: **[TEST-DRAWING-SOURCE-TARGET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/be7e40e2573c721c8b01c52f374de479cc5ca1d0/tests/integration/source/test_drawing_source.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_drawing_source.py::test_final_drawing_declaration | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-export" "Native drawing and model export" "SolidCraft native" "ok" "1 passed" >}}

Execute neutral IR with two components and two drawing declarations.

**Acceptance criteria**

- Explicit creation and actual PDF, PNG, STEP and STL outputs preserve measured geometry.
- Foreign handles, stale handles and incompatible formats fail.
- Linear, face and radial dimensions measure 80, 80 and 10 mm on a known plate.
- Native properties, title block override, revision and note are retained.
- Existing catalog STL quality/chord options are passed only for STL.

Verification ID: `VER-DRAWING-SC-EXPORT`

Verifies: [`BKS-SC-DRAWING-OCCURRENCE`](#bks-sc-drawing-occurrence), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAWING-SC-EXPORT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/be7e40e2573c721c8b01c52f374de479cc5ca1d0/tests/integration/backend/solidcraft/test_adapter_drawing.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_drawing.py::test_native_drawing_and_export | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-saved-dimension" "Native associative dimensions" "Forge native" "ok" "1 passed" >}}

Create a dimension of a public editable plate and reopen the saved document.

**Acceptance criteria**

- The same dimension follows native width edits from 80 to 60 to 80 mm.

Verification ID: `VER-DRAWING-SC-SAVED-DIMENSION`

Verifies: [`BKS-SC-DRAWING-DIMENSIONS`](#bks-sc-drawing-dimensions)

Owner: integration.forge

Test: **[TEST-DRAWING-SC-SAVED-DIMENSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/be7e40e2573c721c8b01c52f374de479cc5ca1d0/tests/integration/forge/test_drawing_native.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_drawing_native.py::test_public_drawing_saved_dimension | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-tangent-edges" "Native tangent-edge presentation and inheritance" "Forge native" "ok" "1 passed" >}}

Create three drawings of a rounded plate and inspect actual sheet lines.

**Acceptance criteria**

- Default and explicit hidden settings omit tangent transitions while silhouettes remain.
- Explicit show draws tangent transitions; per-view false overrides inherited show.
- Geometry remains unchanged.

Verification ID: `VER-DRAWING-SC-TANGENT-EDGES`

Verifies: [`SPEC-DRAWING-TANGENT-EDGES`](#spec-drawing-tangent-edges)

Owner: integration.forge

Test: **[TEST-DRAWING-SC-TANGENT-EDGES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/be7e40e2573c721c8b01c52f374de479cc5ca1d0/tests/integration/forge/test_drawing_native.py#L68)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_drawing_native.py::test_public_drawing_tangent_edges | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2bc027eba1ce0b4cebe1f52af0da8400f704d2ca/step0124/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target) | Final occurrence drawing intent | — |
| [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) | Explicit creation and export | — |
| [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative) | Native associative dimensions | — |
| [`SPEC-DRAWING-TANGENT-EDGES`](#spec-drawing-tangent-edges) | Explicit tangent-edge presentation | — |
| [`BKS-SC-DRAWING-OCCURRENCE`](#bks-sc-drawing-occurrence) | Observe drawing and occurrence identity | [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) |
| [`BKS-SC-DRAWING-DIMENSIONS`](#bks-sc-drawing-dimensions) | Preserve native sheet and dimensions | [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) |

{{< /forge-details >}}

