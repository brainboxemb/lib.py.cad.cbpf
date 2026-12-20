---
title: "Drawing"
---


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed (adopted)**

Source revision: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#drawing--standalone-calls}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-dimension/1.json)

{{< /forge-details >}}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-note/1.json)

{{< /forge-details >}}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-revision/1.json)

{{< /forge-details >}}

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

Scale is the paper-to-model ratio, such as 1:1 or 1:2. An omitted scale inherits the drawing setting. Use visual_style="shaded" for an explicitly shaded view; omit it to retain the inherited style. Set tangent_edges to explicitly show or hide tangent edges. When omitted, a linked view can inherit its parent view's setting; otherwise the drawing or template setting applies. In SolidCraft 0.61.0 the standard isometric view is linked to the front view.

Pass the value through with_drawing(views=...) under the desired view name: front, top, right or iso.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-view/1.json)

{{< /forge-details >}}

### Methods and operators {#drawing--methods-and-operators}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-faces/1.json)

{{< /forge-details >}}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-linear/1.json)

{{< /forge-details >}}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.drawing-radial/1.json)

{{< /forge-details >}}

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

**Sheet and views.** Specify the sheet template, sheet name and default paper-to-model scale. The default template is iso-a4-part. Automatic view placement uses gap_mm in paper millimeters, from 0 to 1000. Use views to provide settings for front, top, right or iso views. Tangent_edges sets the drawing-wide default. Linked views can inherit a parent view's setting; an explicit per-view setting overrides that inheritance.

**Drawing information.** Supply supported properties such as project, part_number, revision, author, organization, description and license. Use title_block to provide text for named title block cells; select built-in or compact style, or retain the template style. Optional revision, notes and dimensions describe annotations and model measurements.

**Creation and export.** This method records the drawing definition; it does not immediately create a sheet or change the reusable component geometry. Build the model first, then explicitly create its drawings using Forge.create_drawings(model). The drawing name identifies the drawing and determines its artifact filename.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Technical plate drawing:** {{< forge-example-link "dev" "examples/technical_drawing/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.with-drawing/1.json)

{{< /forge-details >}}

