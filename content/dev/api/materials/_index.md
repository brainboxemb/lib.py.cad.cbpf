---
title: "Material"
---


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed (stale)**

Source revision: `52c577245f57d469250b7966b433acf498e7c6de`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#material--standalone-calls}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Component material and appearance:** {{< forge-example-link "dev" "examples/component_presentation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.material/1.json)

{{< /forge-details >}}

### Methods and operators {#material--methods-and-operators}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Component material and appearance:** {{< forge-example-link "dev" "examples/component_presentation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.with-material/1.json)

{{< /forge-details >}}

#### Shape3D.with_material {#shape3d-with-material}

**Method** — Assign a physical material to a completed body.

**Usage**

Assign PETG to a body.

```python
from cbpf import Box

body = Box(20, 10, 5).with_material("PETG prototype", density_g_cm3=1.27)
```

**Syntax**

```python
shape.with_material(name, *, density_g_cm3, color=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Name of the material.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB hex color.  |

**Returns:** Shape3D. A new shape with unchanged geometry.

**Behavior and limitations**

Define the material of the body by its name and positive density in grams per cubic centimeter. An optional opaque RGB hexadecimal color specifies the material's default appearance.

Apply the material after the modeling operations. An explicit body appearance takes precedence over the material color. The geometry is unchanged.

{{< forge-details "Complete examples" >}}

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

{{< /forge-details >}}

**Material and independent appearance:** {{< forge-example-link "dev" "examples/presentation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/shape3d.with-material/1.json)

{{< /forge-details >}}

