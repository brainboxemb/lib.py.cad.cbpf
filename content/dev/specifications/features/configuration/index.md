---
title: "Model configurations"
sidebar:
  exclude: true
excludeSearch: true
---

Use one parametric model for multiple sizes or options. A configuration is a named set of parameter values and feature states, not a second body. 

Snapshot **step0185** · passed (stale)

[Modeling Guide](../../../modeling-guide/) · [API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Create two sizes of the same plate

Define the length once, build the plate, then attach the size table to the completed body. Medium is the initially active row. 

{{< forge-size-example "Medium" "80 × 20 × 4 mm" 192.000 "Small" "60 × 20 × 4 mm" 144.000 48.000 >}}

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

{{< /forge-size-example >}}

Select Small to change the length without changing the model script. In SolidCraft the saved document retains the native table; reopening it allows selecting another row. The same mechanism supports named cut suppression and independent parameter drives, as described below. 

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/verification.json) · [Reopened and restored model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/restored.sc) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/execution.json)

{{< forge-variant-previews "https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/preview-medium.png" "https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/preview-small.png" >}}

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-config-final-owner" "Attach to the finished model" >}} | Attach one configuration to a completed final body or component. Refer to actual editable model parameters and exact completed history features. Reject unrelated or duplicate targets and subsequent geometry that would silently discard the configuration.  |
| {{< forge-anchor "spec-config-rows" "Switch named variants" >}} | Define ordered named rows with a declared active row and one cell per column. Parameter cells accept finite numbers in declared display units or nonempty native expression text; suppression cells are boolean. Selecting a row applies its parameter and suppression values.  |
| {{< forge-anchor "spec-config-drive" "Override a dimension independently" >}} | An independent checkbox overrides one configured parameter when enabled. Disabling the drive and activating a row restores that row's base value. The drive is independent of the named row and does not create alternate bodies.  |
| {{< forge-anchor "spec-config-suppression" "Turn a named cut off and on" >}} | Name one supported authored history cut; True means suppressed. An initially suppressed cut retains its history and can be restored. This contract does not cover arbitrary feature groups.  |
| {{< forge-anchor "spec-config-component-box" "Configure independent single-Box components" >}} | A named Box that is the sole direct body of a component may be an explicit configuration suppression column. True suppresses its native creation feature; False restores it. Independent definitions retain independent states even with identical local labels. Linked occurrences share their definition. The initially selected row is applied after ordinary creation. This does not suppress arbitrary occurrences, feature groups or automatic cut switches. |
| {{< forge-anchor "spec-config-definition" "Configure reusable components" >}} | Resolve named features against their exact component definition. Linked occurrences share definition history; independent definitions may have the same local feature name without sharing suppression state.  |
| {{< forge-anchor "spec-config-sheet-pre-fold-switch" "Sheet pre fold switch" >}} | An automatic switch may target an exact full-depth flat sheet cut before folding, including in a reusable component. Linked occurrences share the exact definition switch; initially absent cuts retain native history. |
| {{< forge-anchor "spec-config-sheet-independent-switches" "Switch independent sheet definitions" >}} | Each independently authored sheet definition may declare an automatic cut switch with an exact editable parameter or finite parameter-free fixed length driver, including dimensioned constants and constant arithmetic. Fixed thresholds use canonical millimeters; editable thresholds use the declared input unit. Below the threshold the cut is suppressed; equality is present. Reject derived parameter-dependent drivers and incompatible dimensions. Linked occurrences share the definition target. Shared editable drivers retain one declaration, while independent targets remain distinct. Fixed drivers retain the cut without creating an editable parameter. Duplicate targets and mixed manual configurations are rejected. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Shape3D

#### configure {#shape3d-configure}

Create a table of named design variants for one final body. Each row specifies parameter values and feature suppression states. The active row is applied after SolidCraft builds the geometry.

**Columns and rows.** Supply the actual editable Parameter objects or completed named Feature objects as columns, in the intended order. Each row supplies one value per column. Numeric parameter values use the declared parameter units. Expression strings are validated by SolidCraft. A Boolean True in a feature column suppresses that feature.

**Independent controls.** Use drives to define named checkboxes that override configured parameter values independently of the selected row. The configuration is attached to the completed body; it does not create separate bodies for the different rows.


```python
shape.configure(*, active, columns, rows, drives=None)
```

**Usage**

Define an editable size table.

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Shape3D. The same final shape.

**Complete examples**

**Size table**

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_body/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/shape3d.configure/1.json)

### Components

#### configure {#components-configure}

Define named configuration rows that set editable parameters and suppress or restore named modeling features. Supply the actual Parameter and Feature references as columns, and provide row values in the same order. The active row selects the initial configuration.

Use drives to define independent checkbox overrides of configured parameters. Parameter columns can also change occurrence positions.

**Shared definitions.** Linked occurrences share the feature history of their component definition; suppressing each occurrence independently is not supported. An independent component consisting of one Box may be switched off and on through its named creation feature. This changes its physical geometry, not the occurrence itself.

Apply the configuration to the completed final component. Only one configuration is attached to that component.


```python
component.configure(*, active, columns, rows, drives=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Component. Same completed component.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.configure/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.configure/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.configure/3.json)

#### feature {#components-feature-component}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
component.feature(name)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.feature-component/1.json)

#### feature {#components-feature-occurrence}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
occurrence.feature(name)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.feature-occurrence/1.json)

#### feature {#components-feature-reference}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
child_reference.feature(name)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.feature-reference/1.json)

### Features

#### feature {#features-feature}

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.


```python
feature(name, *, suppressed=False)
```

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Complete examples**

**Legacy named cut pattern**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/features.feature/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Bind exact parameters and features {#bks-sc-config-binding}

Bind authored feature identity to observed native history before table creation. Validate column targets, row values, rule payloads and active state against native observations. Report BACKEND_CONFIGURATION_FAILED on an invalid observation, without claiming transaction rollback. 

Realizes: [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner), [`SPEC-CONFIG-DEFINITION`](#spec-config-definition), [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive)

#### solidcraft · Create and activate native configuration tables {#bks-sc-config-table}

Build a native table with parameter and suppression columns, initially disabled independent drive rules, and the declared active row. Saved documents retain rows and rule state and permit later activation without re-executing the authoring script. 

Realizes: [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive)

#### solidcraft · Preserve native feature suppression {#bks-sc-config-suppression}

Preserve the native timeline cut and observed feature identity. Apply suppression to the exact definition history and allow restoring or suppressing that feature in the saved document. 

Realizes: [`SPEC-CONFIG-SUPPRESSION`](#spec-config-suppression), [`SPEC-CONFIG-DEFINITION`](#spec-config-definition)

#### solidcraft · Bind component creation features {#bks-sc-config-component-box}

Bind the named Box creation feature in its exact independent native component definition. Saved rows remove or restore its physical body; empty definitions and occurrence records can persist. Default BOM, physical mass and closed-body geometry reflect the selected row.

Realizes: [`SPEC-CONFIG-COMPONENT-BOX`](#spec-config-component-box)

#### solidcraft · Sheet pre fold switch {#bks-sc-config-sheet-pre-fold-switch}

Bind the exact pre-fold cut in its native owner. For initially absent stock, record the native cut suppressed before further folding, validate its observed history and unchanged receiver, then install complementary native rules for editable inputs. No temporary longer stock or Python replay.

Realizes: [`SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#spec-config-sheet-pre-fold-switch)

#### solidcraft · Independent sheet switches {#bks-sc-config-independent-sheet-switches}

Bind each switch to its observed native feature identity in the exact definition. Install paired rules for editable drivers in one nominal table. Fixed drivers retain the verified native suppression state without adding table columns or rules. Independent saved parameter edits must preserve unaffected definitions, linked occurrences, formed geometry and flat patterns.

Realizes: [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches)

{{< /forge-details >}}

## Verification evidence

**28 verification obligations** · 8 functional specifications · 6 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-config-frontend-identity" "Retain authored parameter and feature identities" "Frontend unit" "ok" "1 passed" >}}

Construct a final body with a parameter and named cut directly.

**Acceptance criteria**

- Configuration returns the same body.
- Neutral columns retain the exact parameter and history object identities.
- ModelIR retains the attached configuration.

Verification ID: `VER-CONFIG-FRONTEND-IDENTITY`

Verifies: [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner), `shape3d.configure`

Owner: unit.frontend

Test: **[TEST-CONFIG-FRONTEND-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_configuration.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_configuration.py::test_final_shape_configuration_uses_authored_handles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-unrelated-parameter" "Reject unrelated parameters" "Frontend unit" "ok" "1 passed" >}}

Use a distinct same-named parameter declaration in the configuration.

**Acceptance criteria**

- ModelIR construction raises INVALID_CONFIGURATION before backend execution.

Verification ID: `VER-CONFIG-UNRELATED-PARAMETER`

Verifies: [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner)

Owner: unit.frontend

Test: **[TEST-CONFIG-UNRELATED-PARAMETER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_configuration.py#L44)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_configuration.py::test_configuration_rejects_unrelated_parameter | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-frontend-suppression" "Preserve initially suppressed features" "Frontend unit" "ok" "1 passed" >}}

Construct one initially suppressed named cut.

**Acceptance criteria**

- The exact cut remains the feature target.
- The neutral history retains and serializes the suppression flag.

Verification ID: `VER-CONFIG-FRONTEND-SUPPRESSION`

Verifies: [`SPEC-CONFIG-SUPPRESSION`](#spec-config-suppression), `features.feature`

Owner: unit.frontend

Test: **[TEST-CONFIG-FRONTEND-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_configuration.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_configuration.py::test_initial_suppression_preserves_named_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-intent" "Compile configuration rows and drive intent" "Source integration" "ok" "1 passed" >}}

Compile the public table and drive example without a CAD runtime.

**Acceptance criteria**

- The neutral configuration serializes exact typed rows, ordered column identities, active row and independent drive.

Verification ID: `VER-CONFIG-SOURCE-INTENT`

Verifies: [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive), `shape3d.configure`

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L28)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_configuration_preserves_exact_model_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-invalid" "Reject invalid configuration declarations" "Source integration" "ok" "6 passed" >}}

Compile six invalid row, column and drive variations.

**Acceptance criteria**

- Missing active row, wrong suppression type, wrong cell count, scalar row, duplicate column and unrelated drive target each raise INVALID_CONFIGURATION.

Verification ID: `VER-CONFIG-SOURCE-INVALID`

Verifies: [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner), [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive)

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;(60, 0, True)-(60, 0)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;(60, 0, True)-(60, 0, 1)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;(60, 0, True)-60&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;(installed, 1)-(Parameter('installed', 0, unit=''), 1)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;(size_mm, installed, pin)-(size_mm, size_mm, pin)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_configuration_rejects_invalid_intent&#91;active="Medium"-active="Missing"&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-definition" "Resolve exact component definitions" "Source integration" "ok" "1 passed" >}}

Resolve a linked occurrence's feature in compiled model intent.

**Acceptance criteria**

- The column serializes the exact owner-local definition path, not a native ID.
- The same feature through a second reference is rejected as a duplicate column.

Verification ID: `VER-CONFIG-SOURCE-DEFINITION`

Verifies: [`SPEC-CONFIG-DEFINITION`](#spec-config-definition), `components.configure`, `components.feature-reference`

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-DEFINITION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L73)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_component_configuration_references_definition_not_occurrence | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-final-owner" "Reject geometry that discards a configuration" "Source integration" "ok" "1 passed" >}}

Compile a configured body followed by a consuming geometry operation.

**Acceptance criteria**

- The compiler rejects the operation with INVALID_CONFIGURATION instead of discarding the table.

Verification ID: `VER-CONFIG-SOURCE-FINAL-OWNER`

Verifies: [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner)

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-FINAL-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L112)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_configuration_cannot_be_silently_discarded_by_later_geometry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-native-table" "Inspect native tables and saved state" "SolidCraft native" "ok" "1 passed" >}}

Execute direct native configuration commands and saved reopen phases.

**Acceptance criteria**

- The table contains the exact parameter and suppression column names and the three ordered rows.
- Active row and drive rule state persist across reopen.
- Independent bounds and volume agree for every tested row and drive state.
- The same native named cut remains inspectable after restore.

Verification ID: `VER-CONFIG-SC-NATIVE-TABLE`

Verifies: [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table), [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-NATIVE-TABLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_native_configuration.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_native_configuration.py::test_native_configuration_combines_all_three_states | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-native-clamp" "Verify native clamp endpoints" "SolidCraft native" "ok" "1 passed" >}}

Drive the native four-arc clamp control between two binary endpoints.

**Acceptance criteria**

- Repeated activation matches without errors.
- Independent analytic closed-body volume and bounds agree at both endpoints.

Verification ID: `VER-CONFIG-SC-NATIVE-CLAMP`

Verifies: [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table), [`SPEC-CONFIG-DRIVE`](#spec-config-drive)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-NATIVE-CLAMP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_native_configuration.py#L156)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_native_configuration.py::test_native_installed_drive_on_actual_clamp_ring | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-rows-drive" "Apply saved rows and drive overrides" "Forge native" "ok" "1 passed" >}}

Build the configured body once and switch saved rows and drive state.

**Acceptance criteria**

- Initial active row is Medium with the drive disabled.
- Activation matches without errors and the independent closed-body bounds and cut volume agree.
- Disabling the drive restores row geometry.

Verification ID: `VER-CONFIG-PUBLIC-ROWS-DRIVE`

Verifies: [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive), [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-ROWS-DRIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_configuration_saved_rows_and_drive | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-initial-suppression" "Restore and suppress the same feature" "Forge native" "ok" "1 passed" >}}

Save an initially suppressed face-relative Hole and restore then suppress it again.

**Acceptance criteria**

- The same native feature ID is returned on each suppression request.
- The response reports the requested state and no failing feature.
- Independent through-hole volume returns and disappears as requested.

Verification ID: `VER-CONFIG-PUBLIC-INITIAL-SUPPRESSION`

Verifies: [`SPEC-CONFIG-SUPPRESSION`](#spec-config-suppression), [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-INITIAL-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_initial_suppression_of_native_hole | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-independent-child" "Configure independent child definitions" "Forge native" "ok" "1 passed" >}}

Configure one of two independent children sharing a local feature label.

**Acceptance criteria**

- The two named closed bodies retain independent bounds.
- Only the selected RightPlate cut changes volume across saved row activations.

Verification ID: `VER-CONFIG-PUBLIC-INDEPENDENT-CHILD`

Verifies: [`SPEC-CONFIG-DEFINITION`](#spec-config-definition), [`BKS-SC-CONFIG-BINDING`](#bks-sc-config-binding)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-INDEPENDENT-CHILD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L118)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_component_configuration_targets_independent_child_definition | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-binary-clamp" "Verify public clamp endpoints" "Forge native" "ok" "1 passed" >}}

Activate the public four-arc clamp at its supported Free and Installed endpoints.

**Acceptance criteria**

- Exactly one named clamp body is created.
- Independent analytic volume and bounds agree in both binary states.
- All four measured arc radii match the two lip radii and expected inner and outer radii.
- Repeated toggling restores the expected geometry without claiming continuous interpolation.

Verification ID: `VER-CONFIG-PUBLIC-BINARY-CLAMP`

Verifies: [`SPEC-CONFIG-DRIVE`](#spec-config-drive), [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-BINARY-CLAMP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L180)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_free_installed_clamp_ring | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-linked-definition" "Preserve linked component history" "Forge native" "ok" "1 passed" >}}

Activate saved rows through the linked component feature reference.

**Acceptance criteria**

- Both exact occurrence IDs belong to one definition and one created feature.
- The observed definition bodies and occurrence records remain unchanged across activation.
- The shared feature suppression and all returned body volumes match the row.
- The measurement may report one definition body or two occurrence bodies; no separate placement proof is claimed.

Verification ID: `VER-CONFIG-PUBLIC-LINKED-DEFINITION`

Verifies: [`SPEC-CONFIG-DEFINITION`](#spec-config-definition), [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-LINKED-DEFINITION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L273)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_linked_occurrence_configuration_uses_shared_definition | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-size-example" "Execute the documented size example" "Forge native" "ok" "1 passed" >}}

Execute the canonical configured body example and activate Small then restore Medium.

**Acceptance criteria**

- One closed body has independent bounds and volume at both sizes.
- The saved row activation succeeds and matching execution/geometry evidence is retained.

Verification ID: `VER-CONFIG-PUBLIC-SIZE-EXAMPLE`

Verifies: `shape3d.configure`, [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-SIZE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L351)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_configured_body_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-observed-binding" "Reject inconsistent native binding observations" "Backend unit" "ok" "8 passed" >}}

Apply neutral configuration to an exact scripted response sequence with one valid and seven altered observations.

**Acceptance criteria**

- The valid sequence matches independent literal native command payloads including typed row expressions, rule and target IDs.
- Missing binding, wrong feature ID, wrong columns, activation errors, wrong row value, wrong rule expression and wrong target ID raise BACKEND_CONFIGURATION_FAILED in backend_execution.
- The adapter issues no further commands after detecting the mismatch; no rollback is asserted.

Verification ID: `VER-CONFIG-SC-OBSERVED-BINDING`

Verifies: [`BKS-SC-CONFIG-BINDING`](#bks-sc-config-binding)

Owner: unit.backend

Test: **[TEST-CONFIG-SC-OBSERVED-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_configuration_binding.py#L42)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;None-None-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;activation-Configuration activation failed-9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;columns-Native table columns differ-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;feature-id-did not resolve to the authored identity-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;missing-binding-Missing native feature binding-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;row-value-Native configuration state differs-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;rule-value-Native configuration state differs-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_configuration_observed_native_binding&#91;target-id-Native configuration state differs-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-sheet-pattern-switch" "Explore native conditional switching of a folded sheet pattern" "SolidCraft native" "ok" "1 passed" >}}

Install native paired suppression rules on an existing cut and its pattern; edit length, save absent and reopen.

**Acceptance criteria**

- Ordinary length edits switch both exact feature identities without explicit row activation.
- The closed body, flat size, thickness, bend and independent volume agree when the openings are present or absent.
- Exact round opening centers and radii return after reopening the absent state.

Verification ID: `VER-CONFIG-SC-SHEET-PATTERN-SWITCH`

Verifies: [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-SHEET-PATTERN-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L41)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_pattern_suppression_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-sheet-initial-absent" "Explore initially suppressed recorded cut and pattern" "SolidCraft native" "ok" "1 passed" >}}

Create short flat stock and add the two native recorded features initially suppressed; save, reopen and edit.

**Acceptance criteria**

- The initial 50 mm blank is built at the requested length, without a temporary longer stock.
- Both native recorded features are retained without errors and the first saved sheet has no openings.
- An ordinary length edit restores the exact four holes and the same feature IDs, and a return to short stock removes both.

Verification ID: `VER-CONFIG-SC-SHEET-INITIAL-ABSENT`

Verifies: [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-SHEET-INITIAL-ABSENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L122)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_pattern_initial_absence | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-sheet-pre-fold-switch" "Source sheet pre fold switch" "Source integration" "ok" "2 passed" >}}

Compile an automatic pre-fold cut switch in a linked component for active and absent nominal inputs.

**Acceptance criteria**

- Exact authored owner/history path and one editable input persist.
- Nominal row records the correct suppression state.

Verification ID: `VER-CONFIG-SOURCE-SHEET-PRE-FOLD-SWITCH`

Verifies: [`SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#spec-config-sheet-pre-fold-switch)

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-SHEET-PRE-FOLD-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L127)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_sheet_switch_propagates_through_linked_component&#91;120&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_sheet_switch_propagates_through_linked_component&#91;50&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-sheet-pre-fold-switch" "Sc sheet pre fold switch" "SolidCraft native" "ok" "2 passed" >}}

Create a folded sheet with a required cut and optional patterned cut in one linked definition at both initial lengths.

**Acceptance criteria**

- Initially absent cut is recorded suppressed at the requested short length.
- Native feature and linked owner identities remain unchanged during saved length edits.
- Exact physical openings, analytic volumes, formed bounds and flat bend dimensions agree in both states.

Verification ID: `VER-CONFIG-SC-SHEET-PRE-FOLD-SWITCH`

Verifies: [`SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#spec-config-sheet-pre-fold-switch), [`BKS-SC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#bks-sc-config-sheet-pre-fold-switch)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-SHEET-PRE-FOLD-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1415)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_optional_cut_before_fold_in_linked_component&#91;120&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_optional_cut_before_fold_in_linked_component&#91;50&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-independent-sheet-switches" "Source independent sheet switches" "Source integration" "ok" "13 passed" >}}

Compile reusable sheet definitions with fixed, independent and shared editable drivers and linked occurrences.

**Acceptance criteria**

- Exact owner-local target identities and nominal suppression states persist; equality is present.
- Linked occurrences do not duplicate switches, and shared drivers do not duplicate parameter columns.
- Fixed arguments do not introduce editable parameters or configuration columns.
- Dimensioned constants and constant arithmetic give equivalent canonical length and nominal state.
- The original imported M8 rail source retains two definitions, three occurrences, exact fixed switch targets, placements and positive pattern counts.

Verification ID: `VER-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES`

Verifies: [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches)

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-INDEPENDENT-SHEET-SWITCHES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L203)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_independent_sheet_switches_from_reusable_arguments&#91;100&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_independent_sheet_switches_from_reusable_arguments&#91;120&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_independent_sheet_switches_from_reusable_arguments&#91;50&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-FIXED-SHEET-SWITCHES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L243)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_fixed_sheet_switches_have_no_editable_configuration_columns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-SHARED-SHEET-DRIVER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L287)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_independent_sheet_definitions_can_share_one_editable_driver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-FIXED-EXPRESSIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L341)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;DEPTH_CM = 12\nPROFILE_MM = 10-DEPTH_CM - 2 * PROFILE_MM-100&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;DEPTH_MM = 555\nPROFILE_MM = 18-DEPTH_MM - 2 * PROFILE_MM-519&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_CM = 10-FIXED_CM-100&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 100-FIXED_MM-100&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 120-FIXED_MM-120&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 50-FIXED_MM-50&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-ACTUAL-FIXED-RAILS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_fixed_rail_source.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_fixed_rail_source.py::test_actual_fixed_rail_argument_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-FIXED-EXPRESSIONS-STUB](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_fixed_sheet_stub.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_fixed_sheet_stub.py::test_fixed_expression_source_to_stub | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-invalid-sheet-switch" "Source invalid sheet switch" "Source integration" "ok" "10 passed" >}}

Compile invalid fixed drivers and attempt duplicate automatic target binding.

**Acceptance criteria**

- Boolean and nonfinite drivers and duplicate targets raise INVALID_CONFIGURATION.
- Incompatible dimensions, invalid scalar evaluation and derived parameter-dependent drivers raise INVALID_CONFIGURATION.

Verification ID: `VER-CONFIG-SOURCE-INVALID-SHEET-SWITCH`

Verifies: [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches)

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-INVALID-FIXED-SHEET-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L270)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_invalid_fixed_sheet_switch_driver&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_fixed_sheet_switch_driver&#91;float('inf')&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_fixed_sheet_switch_driver&#91;float('nan')&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-DUPLICATE-SHEET-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L311)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_duplicate_automatic_sheet_target_is_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-INVALID-EXPRESSION-SHEET-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L384)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;-Parameter("derived_mm", self.depth_mm + 1)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;-self.depth_mm + 1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;FIXED_DEG = 50-FIXED_DEG&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100-LENGTH_MM * 1e308&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100-LENGTH_MM / 0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100\nWIDTH_MM = 2-LENGTH_MM / WIDTH_MM&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-fixed-sheet-switch" "Sc fixed sheet switch" "Backend unit" "ok" "3 passed" >}}

Verify fixed cut states below, at and above threshold using scripted native observations.

**Acceptance criteria**

- The exact native feature is inspected and no table or rule command is issued.
- Missing identity and inconsistent suppression observations fail closed.

Verification ID: `VER-CONFIG-SC-FIXED-SHEET-SWITCH`

Verifies: [`BKS-SC-CONFIG-INDEPENDENT-SHEET-SWITCHES`](#bks-sc-config-independent-sheet-switches)

Owner: unit.backend

Test: **[TEST-CONFIG-SC-FIXED-SHEET-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_configuration_binding.py#L217)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_fixed_sheet_switch_does_not_create_native_configuration&#91;100&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_fixed_sheet_switch_does_not_create_native_configuration&#91;120&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_configuration_binding.py::test_fixed_sheet_switch_does_not_create_native_configuration&#91;50&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-independent-sheet-switches" "Sc independent sheet switches" "SolidCraft native" "ok" "2 passed" >}}

Build mixed and fixed-only folded definitions with a linked occurrence, edit each dynamic input, save and reopen.

**Acceptance criteria**

- Two editable drivers yield four rules and distinct observed feature targets; fixed definitions yield no rules.
- Independent edits including equality preserve unaffected feature state and exact linked ownership.
- Fixed-only native construction emits no table, rule or parameter declaration and retains the exact fixed cut states after reopen.
- Closed-body bounds and analytic volume, physical openings and flat bend dimensions agree before and after reopen.

Verification ID: `VER-CONFIG-SC-INDEPENDENT-SHEET-SWITCHES`

Verifies: [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches), [`BKS-SC-CONFIG-INDEPENDENT-SHEET-SWITCHES`](#bks-sc-config-independent-sheet-switches)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-INDEPENDENT-SHEET-SWITCHES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1567)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_independent_sheet_switches_saved_edits&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_independent_sheet_switches_saved_edits&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-position" "Switch a display plate between saved positions" "Forge native" "ok" "1 passed" >}}

Build the documented display assembly once, reopen and activate each native row.

**Acceptance criteria**

- Exactly two closed bodies retain volumes of 40000 and 8000 mm3 within 0.001 mm3.
- The screen bounds remain fixed; the plate follows the Front, Rear, Below and Service Y/Z coordinates within 0.001 mm.
- The same two child occurrence IDs persist, the native table matches every requested row, and Front is restored.
- Save the native document, row previews and measured geometry evidence.

Verification ID: `VER-CONFIG-PUBLIC-POSITION`

Verifies: `components.configure`, [`SPEC-CONFIG-ROWS`](#spec-config-rows), `SPEC-OCCURRENCE-EDITABLE-TRANSLATION`

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-POSITION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L464)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_display_plate_configuration | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-sc-optional-components" "Configure two independently created plate components" "SolidCraft native" "ok" "1 passed" >}}

Suppress each component's named Box feature using four saved rows and reopen the saved design.

**Acceptance criteria**

- Front, Rear, Both and None contain 2, 2, 3 and 1 closed bodies with exact independent bounds and volumes.
- Physical mass membership and default BOM include only the active bodies.
- Saved row activation persists after reopen; the same component and occurrence IDs retain only active definition bodies.

Verification ID: `VER-CONFIG-SC-OPTIONAL-COMPONENTS`

Verifies: [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table), [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression)

Owner: integration.backend.solidcraft

Test: **[TEST-CONFIG-SC-OPTIONAL-COMPONENTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_native_configuration.py#L263)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_native_configuration.py::test_native_optional_components | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-component-box" "Preserve independent creation feature handles" "Source integration" "ok" "4 passed" >}}

Compile the display model and compare exact owner paths and four rows.

**Acceptance criteria**

- Both distinct named Box targets retain their exact component owner paths.
- The four boolean rows and active row match the authored intent.
- Reject root Box and dependent Box creation targets and initially suppressed Boxes.

Verification ID: `VER-CONFIG-SOURCE-COMPONENT-BOX`

Verifies: [`SPEC-CONFIG-COMPONENT-BOX`](#spec-config-component-box), `features.feature`, `components.configure`

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L428)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_independent_box_creation_columns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-INVALID-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_configuration_source.py#L467)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with Component("Part") as model:\n    with feature("Body") as box:\n        body = Box(80, 2, 50)\n    body - Box(4, 4, 4)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body") as box:\n    model = Box(80, 2, 50)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body", suppressed=True):\n    model = Box(80, 2, 50)-INVALID_FEATURE&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-public-component-box" "Switch independently authored display plates" "Forge native" "ok" "1 passed" >}}

Execute the public display model once, reopen, activate all four saved rows and restore Front.

**Acceptance criteria**

- Front, Rear, Both and None contain 2, 2, 3 and 1 closed bodies with exact positions and volumes.
- Both creation feature identities and all component and occurrence records survive row activation.
- The default BOM includes only active parts with their expected mass.
- The saved native document retains all four rows; Front is restored and measured.

Verification ID: `VER-CONFIG-PUBLIC-COMPONENT-BOX`

Verifies: [`SPEC-CONFIG-COMPONENT-BOX`](#spec-config-component-box), [`BKS-SC-CONFIG-COMPONENT-BOX`](#bks-sc-config-component-box)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L549)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_optional_display_components | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner) | Attach to the finished model | — |
| [`SPEC-CONFIG-ROWS`](#spec-config-rows) | Switch named variants | — |
| [`SPEC-CONFIG-DRIVE`](#spec-config-drive) | Override a dimension independently | — |
| [`SPEC-CONFIG-SUPPRESSION`](#spec-config-suppression) | Turn a named cut off and on | — |
| [`SPEC-CONFIG-COMPONENT-BOX`](#spec-config-component-box) | Configure independent single-Box components | — |
| [`SPEC-CONFIG-DEFINITION`](#spec-config-definition) | Configure reusable components | — |
| [`SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#spec-config-sheet-pre-fold-switch) | Sheet pre fold switch | — |
| [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches) | Switch independent sheet definitions | — |
| [`BKS-SC-CONFIG-BINDING`](#bks-sc-config-binding) | Bind exact parameters and features | [`SPEC-CONFIG-FINAL-OWNER`](#spec-config-final-owner), [`SPEC-CONFIG-DEFINITION`](#spec-config-definition), [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive) |
| [`BKS-SC-CONFIG-TABLE`](#bks-sc-config-table) | Create and activate native configuration tables | [`SPEC-CONFIG-ROWS`](#spec-config-rows), [`SPEC-CONFIG-DRIVE`](#spec-config-drive) |
| [`BKS-SC-CONFIG-SUPPRESSION`](#bks-sc-config-suppression) | Preserve native feature suppression | [`SPEC-CONFIG-SUPPRESSION`](#spec-config-suppression), [`SPEC-CONFIG-DEFINITION`](#spec-config-definition) |
| [`BKS-SC-CONFIG-COMPONENT-BOX`](#bks-sc-config-component-box) | Bind component creation features | [`SPEC-CONFIG-COMPONENT-BOX`](#spec-config-component-box) |
| [`BKS-SC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#bks-sc-config-sheet-pre-fold-switch) | Sheet pre fold switch | [`SPEC-CONFIG-SHEET-PRE-FOLD-SWITCH`](#spec-config-sheet-pre-fold-switch) |
| [`BKS-SC-CONFIG-INDEPENDENT-SHEET-SWITCHES`](#bks-sc-config-independent-sheet-switches) | Independent sheet switches | [`SPEC-CONFIG-SHEET-INDEPENDENT-SWITCHES`](#spec-config-sheet-independent-switches) |

{{< /forge-details >}}

