---
title: "Technical drawings"
sidebar:
  exclude: true
excludeSearch: true
---

Define a technical drawing of a completed component or selected occurrence.

Snapshot **step0193** · passed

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-drawing-final-target" "Final occurrence drawing intent" >}} | Drawing declarations target exact final occurrences, without modifying reusable definitions or performing native geometry or drawing creation. |
| {{< forge-anchor "spec-drawing-explicit" "Explicit creation and export" >}} | Execute geometry first. Create drawing sheets explicitly and export realized model and drawing results synchronously using one interface. Invalid or foreign results must be rejected. |
| {{< forge-anchor "spec-drawing-associative" "Native associative dimensions" >}} | Standard drawing views, notes, metadata and dimensions are native sheet records. Saved geometry edits update native dimensions without reexecuting Python model source. |
| {{< forge-anchor "spec-drawing-tangent-edges" "Explicit tangent-edge presentation" >}} | Drawing-wide and individual view tangent-edge settings may explicitly show or hide smooth face transitions. Omitted values retain native template and view inheritance. Presentation does not change model geometry. |
| {{< forge-anchor "spec-drawing-title-block" "Explicit title block style" >}} | Drawing declarations accept built-in, compact and iso-7200 title block styles. None retains the template setting. Unknown styles are rejected. Selecting a style preserves the supplied named text cells and does not change model geometry. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0193**

Qualified source: `3d95ca4464c562d75219dde6dac15ce894dfe9a3`

Qualification: **passed**

### Components

#### with_drawing {#components-with-drawing}

Declare a drawing of the completed model. For a standalone component, omit target to draw that component. For an unnamed assembly selection, supply the exact final member to draw.

**Sheet and views.** Specify the sheet template, sheet name and default paper-to-model scale. The default template is iso-a4-part. Automatic view placement uses gap_mm in paper millimeters, from 0 to 1000. Use views to provide settings for front, top, right or iso views. Tangent_edges sets the drawing-wide default. Linked views can inherit a parent view's setting; an explicit per-view setting overrides that inheritance.

**Drawing information.** Supply supported properties such as project, part_number, revision, author, organization, description and license. Use title_block to provide text for named title block cells; select built-in, compact or iso-7200, or retain the template style. Use iso-7200 when the drawing needs identification_number and document_status cells. Optional revision, notes and dimensions describe annotations and model measurements.

**Creation and export.** This method records the drawing definition; it does not immediately create a sheet or change the reusable component geometry. Build the model first, then explicitly create its drawings using Forge.create_drawings(model). The drawing name identifies the drawing and determines its artifact filename.


```python
component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)
```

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
| title_block_style | str &#124; None | — | None | Title block style: built-in, compact, iso-7200 or None for the template setting.  |
| revision | DrawingRevision &#124; None | — | None | Optional DrawingRevision value.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | DrawingNote values to place on the sheet.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | DrawingDimension values identifying measurements on the model.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The same component or assembly with its drawing declaration.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.with-drawing/1.json)

#### DrawingView {#components-drawing-view}

Define presentation settings for one standard view. Supply at as a paper XY position in millimeters, or leave it unset for automatic placement.

Scale is the paper-to-model ratio, such as 1:1 or 1:2. An omitted scale inherits the drawing setting. Use visual_style="shaded" for an explicitly shaded view; omit it to retain the inherited style. Set tangent_edges to explicitly show or hide tangent edges. When omitted, a linked view can inherit its parent view's setting; otherwise the drawing or template setting applies. In SolidCraft 0.61.0 the standard isometric view is linked to the front view.

Pass the value through with_drawing(views=...) under the desired view name: front, top, right or iso.


```python
DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)
```

**Usage**

Set the front view at a paper coordinate and make the isometric view shaded. Pass the values through Component.with_drawing(views=...).

```python
from cbpf import DrawingView

views = {
    "front": DrawingView(at=(65, 110)),
    "iso": DrawingView(at=(220, 150), visual_style="shaded"),
}
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| at | XY &#124; None | — | None | View position as paper XY coordinates in mm; None leaves automatic placement.  |
| scale | str &#124; None | — | None | Paper-to-model scale, for example 1:1; None inherits the drawing setting.  |
| visual_style | str &#124; None | — | None | Use shaded for an explicit shaded view; None retains the inherited style.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-view/1.json)

#### DrawingNote {#components-drawing-note}

Create a nonempty text annotation positioned at an XY coordinate in paper millimeters. The coordinate is on the drawing sheet, not in the 3D model.

Cap_mm specifies the printed capital-letter height, from 0.5 to 100 mm. Use left, centre or right to align the text relative to the given point.

Pass the returned DrawingNote value to with_drawing(notes=...). This describes an annotation without modifying model geometry.


```python
DrawingNote(content, at, cap_mm=3.5, align='left')
```

**Usage**

Create a note at a paper coordinate, then pass it to Component.with_drawing(notes=...).

```python
from cbpf import DrawingNote

note = DrawingNote("All dimensions in mm", (20, 25))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| content | str | — | Required | Text to display on the sheet.  |
| at | XY | — | Required | Note position as paper XY coordinates in mm.  |
| cap_mm | float | — | 3.5 | Height of capital letters on paper in mm, from 0.5 to 100.  |
| align | str | — | left | Text alignment relative to at: left, centre or right.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-note/1.json)

#### DrawingRevision {#components-drawing-revision}

Record the revision identifier, description, designer, checker and date as text. Supply at least one nonempty field. Set hidden=True if the row should be retained but not displayed on the sheet.

Pass the returned DrawingRevision to with_drawing(revision=...). These values describe drawing revision information, not a change to the part geometry.


```python
DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)
```

**Usage**

Set revision A and hide the revision row on the sheet, as in the technical drawing example. Pass the value through Component.with_drawing(revision=...).

```python
from cbpf import DrawingRevision

revision = DrawingRevision(revision="A", hidden=True)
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-revision/1.json)

#### DrawingDimension {#components-drawing-dimension}

Describe a measurement to include in a drawing of the completed model. Select the front, top, right or iso view.

**Measurement type.** Use linear for two model points, faces for two parallel planar faces, or radial for a circular edge seen face-on. Linear and faces require a and b and accept aligned, horizontal or vertical direction. Radial requires edge instead and can request radius or diameter. The selection coordinates refer to the 3D model, not to the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The definition records an annotation; it does not change model geometry. Pass it to with_drawing(dimensions=...). The linear(), faces() and radial() factories provide shorter forms for the corresponding measurements.


```python
DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For an 80 mm wide centered plate, select its two parallel side faces. Pass the value through Component.with_drawing(dimensions=...). The faces, linear and radial factories below are shorter ways to express a particular kind.

```python
from cbpf import DrawingDimension

width = DrawingDimension(
    "front", "faces", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-dimension/1.json)

#### linear {#components-drawing-linear}

Supply two XYZ points in the model coordinate system and choose the drawing view. Use aligned, horizontal or vertical orientation to specify how the dimension is displayed in that view.

The points identify the model geometry to measure, not positions on the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).


```python
DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For a centered 80 × 50 × 8 mm plate, pick the two corners of its top front edge. The picks are model coordinates, not paper coordinates.

```python
from cbpf import DrawingDimension

width = DrawingDimension.linear(
    "top", (-40, -25, 4), (40, -25, 4),
    direction="horizontal",
)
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-linear/1.json)

#### faces {#components-drawing-faces}

Select two parallel planar faces by supplying one XYZ point on each face in model coordinates. Choose the drawing view in which the dimension should appear and use aligned, horizontal or vertical orientation.

The dimension measures the selected model geometry rather than a distance between paper points. It is associated with the model measurement.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).


```python
DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

Measure the width between the side faces of a centered 80 mm wide plate in the front view.

```python
from cbpf import DrawingDimension

width = DrawingDimension.faces(
    "front", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-faces/1.json)

#### radial {#components-drawing-radial}

Specify a point on the circular edge in model XYZ coordinates. Choose a drawing view that sees the circle face-on. Set diameter=True to request a diameter, False for a radius, or omit it to use the SolidCraft choice.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The returned definition identifies a measurement on the existing model, not a geometric change. Pass it to with_drawing(dimensions=...).


```python
DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For a centered 10 mm bore in an 8 mm thick plate, pick a point on the top circular edge. The top view must see the edge face-on.

```python
from cbpf import DrawingDimension

bore = DrawingDimension.radial(
    "top", (3, 4, 4), diameter=True,
    line_through_mm=(115, 165),
)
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/api-examples/components.drawing-radial/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Observe drawing and occurrence identity {#bks-sc-drawing-occurrence}

Bind observed native component, occurrence, sheet and view identities in the current persistent session. Assign the selected occurrence to the front view; derived standard views inherit that occurrence. Reject mismatched or stale handles.

Realizes: [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

#### solidcraft · Preserve native sheet and dimensions {#bks-sc-drawing-dimensions}

Create native standard views and associative dimensions. Save and reopen native drawings; export PDF and PNG in the same active native session.

Realizes: [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 5 functional specifications · 2 backend specifications

Snapshot: **step0193** · Qualification: **passed**

Qualified source: `3d95ca4464c562d75219dde6dac15ce894dfe9a3`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-drawing-source-target" "Preserve final occurrence declaration" "Source integration" "ok" "1 passed" >}}

Compile explicit and implicit public drawing declarations.

**Acceptance criteria**

- Exact target identity is retained without modifying reusable definitions.

Verification ID: `VER-DRAWING-SOURCE-TARGET`

Verifies: [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target)

Owner: integration.source

Test: **[TEST-DRAWING-SOURCE-TARGET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3d95ca4464c562d75219dde6dac15ce894dfe9a3/tests/integration/source/test_drawing_source.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_drawing_source.py::test_final_drawing_declaration | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-export" "Native drawing and model export" "SolidCraft native" "ok" "2 passed" >}}

Execute neutral IR with two components and two drawing declarations.

**Acceptance criteria**

- Explicit creation and actual PDF, PNG, STEP and STL outputs preserve measured geometry.
- All three derived views inherit the exact front occurrence, including an explicit isometric style and saved reopen.
- Foreign handles, stale handles and incompatible formats fail.
- Linear, face and radial dimensions measure 80, 80 and 10 mm on a known plate.
- Native properties, title block override, revision and note are retained.
- Existing catalog STL quality/chord options are passed only for STL.

Verification ID: `VER-DRAWING-SC-EXPORT`

Verifies: [`BKS-SC-DRAWING-OCCURRENCE`](#bks-sc-drawing-occurrence), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAWING-SC-EXPORT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3d95ca4464c562d75219dde6dac15ce894dfe9a3/tests/integration/backend/solidcraft/test_adapter_drawing.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_drawing.py::test_native_drawing_and_export | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-DRAWING-SC-ISO7200](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3d95ca4464c562d75219dde6dac15ce894dfe9a3/tests/integration/backend/solidcraft/test_adapter_drawing.py#L218)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_drawing.py::test_iso7200_title_block | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-saved-dimension" "Native associative dimensions" "Forge native" "ok" "1 passed" >}}

Create a dimension of a public editable plate and reopen the saved document.

**Acceptance criteria**

- The same dimension follows native width edits from 80 to 60 to 80 mm.

Verification ID: `VER-DRAWING-SC-SAVED-DIMENSION`

Verifies: [`BKS-SC-DRAWING-DIMENSIONS`](#bks-sc-drawing-dimensions)

Owner: integration.forge

Test: **[TEST-DRAWING-SC-SAVED-DIMENSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3d95ca4464c562d75219dde6dac15ce894dfe9a3/tests/integration/forge/test_drawing_native.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_drawing_native.py::test_public_drawing_saved_dimension | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drawing-sc-tangent-edges" "Native tangent-edge presentation and inheritance" "Forge native" "ok" "1 passed" >}}

Create three drawings of a rounded plate and inspect actual sheet lines.

**Acceptance criteria**

- Default and explicit hidden settings omit tangent transitions while silhouettes remain.
- Explicit show draws tangent transitions; per-view false overrides inherited show.
- The linked standard isometric view inherits the front view's tangent setting, and the projected tangent line follows that setting.
- Geometry remains unchanged.

Verification ID: `VER-DRAWING-SC-TANGENT-EDGES`

Verifies: [`SPEC-DRAWING-TANGENT-EDGES`](#spec-drawing-tangent-edges)

Owner: integration.forge

Test: **[TEST-DRAWING-SC-TANGENT-EDGES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3d95ca4464c562d75219dde6dac15ce894dfe9a3/tests/integration/forge/test_drawing_native.py#L69)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_drawing_native.py::test_public_drawing_tangent_edges | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04ef484172e2e792cae5cd1aabe0b30042b08e60/step0193/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target) | Final occurrence drawing intent | — |
| [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) | Explicit creation and export | — |
| [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative) | Native associative dimensions | — |
| [`SPEC-DRAWING-TANGENT-EDGES`](#spec-drawing-tangent-edges) | Explicit tangent-edge presentation | — |
| [`SPEC-DRAWING-TITLE-BLOCK`](#spec-drawing-title-block) | Explicit title block style | — |
| [`BKS-SC-DRAWING-OCCURRENCE`](#bks-sc-drawing-occurrence) | Observe drawing and occurrence identity | [`SPEC-DRAWING-FINAL-TARGET`](#spec-drawing-final-target), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) |
| [`BKS-SC-DRAWING-DIMENSIONS`](#bks-sc-drawing-dimensions) | Preserve native sheet and dimensions | [`SPEC-DRAWING-ASSOCIATIVE`](#spec-drawing-associative), [`SPEC-DRAWING-EXPLICIT`](#spec-drawing-explicit) |

{{< /forge-details >}}

