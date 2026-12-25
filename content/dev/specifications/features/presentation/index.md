---
title: "Body and component material and appearance"
sidebar:
  exclude: true
excludeSearch: true
---

Assign a physical material to a completed body.

Snapshot **step0185** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Material and independent appearance

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-pres-value" "Value" >}} | Material is an immutable design-owned value, not a CAD parameter. Trim names, require 1 to 128 characters and finite positive density at most 1000 g/cm3; normalize opaque #RRGGBB colors. Material and appearance are independent. |
| {{< forge-anchor "spec-pres-body" "Body" >}} | Annotate a final body without changing geometry. Return a new Shape; repeated assignments replace only their own category, and explicit appearance wins over material color. Reject consuming an already annotated body in unsupported geometry operations. |
| {{< forge-anchor "spec-pres-copy" "Copy" >}} | An independent body copy retains explicit source material and appearance unless explicitly overridden in the same category. |
| {{< forge-anchor "spec-pres-component" "Component" >}} | A completed component may receive independent typed material and RGB defaults by direct context or fluent methods returning the same handle. Defaults apply to directly owned final bodies only; each explicit body category wins independently. |
| {{< forge-anchor "spec-pres-seal" "Seal" >}} | Seal the completed component before exposing its IR, copying, placing, referencing or configuring it. Reject subsequent default assignment rather than replacing referenced identity. |
| {{< forge-anchor "spec-pres-ownership" "Ownership" >}} | Nested definitions remain independent; linked occurrences share their source definition and presentation. Distinct definitions can choose different presentation. |
| {{< forge-anchor "spec-pres-factory" "Factory" >}} | Existing decorated factory constructor arguments named material and appearance remain ordinary user arguments and are not intercepted. |
| {{< forge-anchor "spec-pres-scope" "Scope" >}} | Reject component defaults on unsupported multi-result body roots instead of guessing a target identity. |
| {{< forge-anchor "spec-pres-immutable-factory" "Immutable factory" >}} | Factory-level material and appearance assignment creates an immutable callable definition variant without geometry authoring or mutation of the original. Equivalent variants may share compatible local definitions; distinct presentation remains separate. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Shape3D

#### with_material {#shape3d-with-material}

Define the material of the body by its name and positive density in grams per cubic centimeter. An optional opaque RGB hexadecimal color specifies the material's default appearance.

Apply the material after the modeling operations. An explicit body appearance takes precedence over the material color. The geometry is unchanged.


```python
shape.with_material(name, *, density_g_cm3, color=None)
```

**Usage**

Assign PETG to a body.

```python
from cbpf import Box

body = Box(20, 10, 5).with_material("PETG prototype", density_g_cm3=1.27)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Name of the material.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB hex color.  |

**Returns:** Shape3D. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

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

#### with_appearance {#shape3d-with-appearance}

Assign an opaque RGB color using a hexadecimal string such as "#B80D0A". Apply the appearance after the modeling operations.

An explicitly assigned appearance overrides the material's default color. The physical material, density and body geometry remain unchanged.


```python
shape.with_appearance(color)
```

**Usage**

Color a body red.

```python
from cbpf import Box

body = Box(20, 10, 5).with_appearance("#B80D0A")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque RGB hex color.  |

**Returns:** Shape3D. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/shape3d.with-appearance/1.json)

### Components

#### Material {#components-material}

Create an immutable material value to assign to bodies or component definitions. The name must contain 1 to 128 characters after trimming spaces. Choose a design-specific name rather than the name of a built-in CAD material.

**Density.** Specify a finite positive value in grams per cubic centimeter, at most 1000. Density determines mass from material volume. For example, 2.7 g/cm³ represents 2700 kg/m³.

**Color.** An optional opaque RGB value such as "#A0A0A0" defines the default display color independently of density. A material value does not create geometry or an editable model parameter.


```python
Material(name, *, density_g_cm3, color=None)
```

**Usage**

Define a reusable physical material.

```python
from cbpf import Box, Component, Material

petg = Material("PETG", density_g_cm3=1.27, color="#30343B")
with Component("Bracket", material=petg):
    Box(10, 10, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Design-specific material name.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³; maximum 1000.  |
| color | str &#124; None | — | None | Optional opaque RGB default.  |

**Returns:** MaterialIR. A reusable immutable material value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.material/1.json)

#### with_material {#components-with-material}

Assign a Material value after the component has been built and before copying, placing or otherwise exposing the definition.

The material applies to directly owned final bodies. An explicit material on a body takes precedence. Independently owned nested components retain their own materials.

This changes the completed component and returns it without rebuilding geometry.


```python
component.with_material(material)
```

**Usage**

Set the material of a completed component.

```python
from cbpf import Box, Component, Material

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_material(Material("PETG", density_g_cm3=1.27))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR | — | Required | Immutable Material value.  |

**Returns:** Component. The same completed component.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.with-material/1.json)

#### with_appearance {#components-with-appearance}

Set an opaque hexadecimal RGB display color, such as "#336699", on a completed component before exposing its definition.

A body's explicit appearance takes precedence over this default. The operation changes display color only; density, mass and geometry remain unchanged. The method returns the same component.


```python
component.with_appearance(color)
```

**Usage**

Give a completed component a default display color.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_appearance("#FF8000")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque hex RGB display color.  |

**Returns:** Component. The same completed component.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.with-appearance/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Order {#bks-sc-pres-order}

Assign physical material to the observed final body before the explicit display color. Keep geometry and independent mass unchanged by color.

Realizes: [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COPY`](#spec-pres-copy)

#### solidcraft · Roots {#bks-sc-pres-roots}

Resolve effective presentation independently for each direct final root. Do not repaint nested definitions or guess multi-result identities; linked occurrences share the definition.

Realizes: [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership), [`SPEC-PRES-SCOPE`](#spec-pres-scope)

#### solidcraft · Material {#bks-sc-pres-material}

Reuse a matching design-owned native material case-insensitively and create it only when needed. Conflicting authored or existing document definitions, including built-ins, fail before native geometry edits.

Realizes: [`SPEC-PRES-VALUE`](#spec-pres-value), [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COMPONENT`](#spec-pres-component)

#### solidcraft · Persist {#bks-sc-pres-persist}

Saved native documents retain effective material and appearance through reopen and supported parameter edits; mass follows measured geometry and fixed physical density.

Realizes: [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COPY`](#spec-pres-copy), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership)

#### solidcraft · Observation {#bks-sc-pres-observation}

Validate native assignment identity and returned color; reject invalid observations instead of claiming successful presentation.

Realizes: [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COMPONENT`](#spec-pres-component)

{{< /forge-details >}}

## Verification evidence

**27 verification obligations** · 9 functional specifications · 5 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-pres-body-order" "Body order" "Source integration" "ok" "1 passed" >}}

Construct both annotation orders on the same Boolean body and translate.

**Acceptance criteria**

- Both IR values agree, geometry identity is unchanged, the original remains unannotated, normalized RGB and final plan material/appearance agree.

Verification ID: `VER-PRES-BODY-ORDER`

Verifies: [`SPEC-PRES-BODY`](#spec-pres-body), [`BKS-SC-PRES-ORDER`](#bks-sc-pres-order)

Owner: integration.source

Test: **[TEST-PRES-BODY-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_presentation_translation.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_presentation_translation.py::test_presentation_is_immutable_and_order_independent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-density" "Density" "Frontend unit" "ok" "5 passed" >}}

Try five invalid body material densities.

**Acceptance criteria**

- Zero, negative, greater than 1000, NaN and Boolean densities raise ForgeError.

Verification ID: `VER-PRES-DENSITY`

Verifies: [`SPEC-PRES-VALUE`](#spec-pres-value)

Owner: unit.frontend

Test: **[TEST-PRES-DENSITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_body_presentation_intent.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_density&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_density&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_density&#91;1001&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_density&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_density&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-rgb" "Rgb" "Frontend unit" "ok" "4 passed" >}}

Try four invalid explicit body colors.

**Acceptance criteria**

- Named, short, eight-digit and None colors raise ForgeError.

Verification ID: `VER-PRES-RGB`

Verifies: [`SPEC-PRES-VALUE`](#spec-pres-value)

Owner: unit.frontend

Test: **[TEST-PRES-RGB](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_body_presentation_intent.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_appearance&#91;#12345678&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_appearance&#91;#123&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_appearance&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_body_presentation_intent.py::test_invalid_appearance&#91;red&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-final" "Final" "Source integration" "ok" "1 passed" >}}

Annotate a body before consuming it with a Boolean cut and translate.

**Acceptance criteria**

- Translation raises ForgeError.

Verification ID: `VER-PRES-FINAL`

Verifies: [`SPEC-PRES-BODY`](#spec-pres-body)

Owner: integration.source

Test: **[TEST-PRES-FINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_presentation_translation.py#L35)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_presentation_translation.py::test_presentation_before_boolean_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-copy-plan" "Copy plan" "Source integration" "ok" "1 passed" >}}

Translate a material-annotated source and a moved copy with explicit appearance.

**Acceptance criteria**

- Source plan retains material, the bound move requests a native copy and final plan retains the copy color.

Verification ID: `VER-PRES-COPY-PLAN`

Verifies: [`SPEC-PRES-COPY`](#spec-pres-copy), [`BKS-SC-PRES-ORDER`](#bks-sc-pres-order)

Owner: integration.source

Test: **[TEST-PRES-COPY-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_presentation_translation.py#L48)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_presentation_translation.py::test_copy_source_is_annotated_before_copy | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-replace" "Replace" "Frontend unit" "ok" "1 passed" >}}

Replace the material twice on an appearance-annotated body.

**Acceptance criteria**

- Last material wins, appearance is retained and the original has no material.

Verification ID: `VER-PRES-REPLACE`

Verifies: [`SPEC-PRES-BODY`](#spec-pres-body)

Owner: unit.frontend

Test: **[TEST-PRES-REPLACE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_body_presentation_intent.py#L32)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_presentation_intent.py::test_repeated_annotation_replaces_only_its_category | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-context" "Context" "Frontend unit" "ok" "1 passed" >}}

Compare context defaults and fluent defaults.

**Acceptance criteria**

- Fluent calls return the same component, both IR values agree, material identity is retained and no CAD parameter is published.

Verification ID: `VER-PRES-CONTEXT`

Verifies: [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`SPEC-PRES-VALUE`](#spec-pres-value)

Owner: unit.frontend

Test: **[TEST-PRES-CONTEXT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_context_and_fluent_defaults_match | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-factory" "Factory" "Frontend unit" "ok" "1 passed" >}}

Pass material and appearance arguments to a decorated class factory.

**Acceptance criteria**

- Body receives the explicit annotations; component material remains unset.

Verification ID: `VER-PRES-FACTORY`

Verifies: [`SPEC-PRES-FACTORY`](#spec-pres-factory)

Owner: unit.frontend

Test: **[TEST-PRES-FACTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_existing_factory_fields_not_intercepted | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-exposure" "Exposure" "Frontend unit" "ok" "5 passed" >}}

Expose a completed component by copy, move, to_ir, child or feature access.

**Acceptance criteria**

- Each subsequent appearance assignment raises the expected diagnostic and retains the original IR identity.

Verification ID: `VER-PRES-EXPOSURE`

Verifies: [`SPEC-PRES-SEAL`](#spec-pres-seal)

Owner: unit.frontend

Test: **[TEST-PRES-EXPOSURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L57)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_assignment_after_exposure_rejected&#91;child&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_component_presentation_intent.py::test_assignment_after_exposure_rejected&#91;copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_component_presentation_intent.py::test_assignment_after_exposure_rejected&#91;feature&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_component_presentation_intent.py::test_assignment_after_exposure_rejected&#91;move&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_component_presentation_intent.py::test_assignment_after_exposure_rejected&#91;to_ir&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-link-intent" "Link intent" "Frontend unit" "ok" "1 passed" >}}

Annotate a nested child then create a linked copy.

**Acceptance criteria**

- Linked source is the exact child definition; material identity is retained and subsequent assignment fails.

Verification ID: `VER-PRES-LINK-INTENT`

Verifies: [`SPEC-PRES-SEAL`](#spec-pres-seal), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership)

Owner: unit.frontend

Test: **[TEST-PRES-LINK-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_frozen_child_and_linked_definition_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-precedence-plan" "Precedence plan" "Source integration" "ok" "1 passed" >}}

Plan five directly owned roots with defaults, explicit categories and a copy.

**Acceptance criteria**

- Ordered effective material names and appearance colors exactly match the independent expected lists.

Verification ID: `VER-PRES-PRECEDENCE-PLAN`

Verifies: [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`SPEC-PRES-COPY`](#spec-pres-copy), [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots)

Owner: integration.source

Test: **[TEST-PRES-PRECEDENCE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_presentation_translation.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_presentation_translation.py::test_plan_explicit_copy_annotations_and_default_precedence | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-invalid-component" "Invalid component" "Frontend unit" "ok" "1 passed" >}}

Try invalid typed component material, named appearance and zero material density.

**Acceptance criteria**

- All three requests raise ForgeError.

Verification ID: `VER-PRES-INVALID-COMPONENT`

Verifies: [`SPEC-PRES-VALUE`](#spec-pres-value), [`SPEC-PRES-COMPONENT`](#spec-pres-component)

Owner: unit.frontend

Test: **[TEST-PRES-INVALID-COMPONENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L102)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_invalid_component_defaults_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-config-seal" "Config seal" "Frontend unit" "ok" "1 passed" >}}

Configure a material-annotated component and attempt later appearance assignment.

**Acceptance criteria**

- Assignment fails with the before-exposing diagnostic.

Verification ID: `VER-PRES-CONFIG-SEAL`

Verifies: [`SPEC-PRES-SEAL`](#spec-pres-seal)

Owner: unit.frontend

Test: **[TEST-PRES-CONFIG-SEAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_presentation_intent.py#L116)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_presentation_intent.py::test_configuration_seals_component_defaults | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-multibody-guard" "Multibody guard" "Source integration" "ok" "1 passed" >}}

Plan a component default with a two-body linear pattern root.

**Acceptance criteria**

- Planning rejects the root with the single-body roots diagnostic.

Verification ID: `VER-PRES-MULTIBODY-GUARD`

Verifies: [`SPEC-PRES-SCOPE`](#spec-pres-scope), [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots)

Owner: integration.source

Test: **[TEST-PRES-MULTIBODY-GUARD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_presentation_translation.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_presentation_translation.py::test_multi_body_pattern_defaults_fail_before_execution | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-body-native" "Body native" "Forge native" "ok" "2 passed" >}}

Execute both annotation orders on a cut body alongside an independent unassigned body.

**Acceptance criteria**

- Analytic cut volume and mass agree; the exact material and RGB are assigned to Part and Other does not share the material.

Verification ID: `VER-PRES-BODY-NATIVE`

Verifies: [`SPEC-PRES-BODY`](#spec-pres-body), [`BKS-SC-PRES-ORDER`](#bks-sc-pres-order)

Owner: integration.forge

Test: **[TEST-PRES-BODY-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_presentation_native.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_presentation_native.py::test_public_final_body_presentation&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_presentation_native.py::test_public_final_body_presentation&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-copy-native" "Copy native" "Forge native" "ok" "1 passed" >}}

Create annotated source, differently colored copy and case-insensitive material reuse; reopen and edit height.

**Acceptance criteria**

- Exactly one material creation is issued; initial and reopened mass, material and RGB agree; original and copy volumes change from 2000 to 2400 after the saved edit.

Verification ID: `VER-PRES-COPY-NATIVE`

Verifies: [`SPEC-PRES-COPY`](#spec-pres-copy), [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material), [`BKS-SC-PRES-PERSIST`](#bks-sc-pres-persist)

Owner: integration.forge

Test: **[TEST-PRES-COPY-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_presentation_native.py#L55)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_presentation_native.py::test_public_copy_material_reuse_and_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-body-conflict" "Body conflict" "Forge native" "ok" "1 passed" >}}

Execute two body material definitions sharing a case-insensitive name with different densities.

**Acceptance criteria**

- ForgeError names the conflict, measure is empty and no backend geometry command is recorded.

Verification ID: `VER-PRES-BODY-CONFLICT`

Verifies: [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material)

Owner: integration.forge

Test: **[TEST-PRES-BODY-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_presentation_native.py#L101)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_presentation_native.py::test_public_conflicting_materials_fail_before_geometry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-body-example" "Body example" "Forge native" "ok" "1 passed" >}}

Execute the canonical body presentation example.

**Acceptance criteria**

- One named Part is created; volume, analytic mass, exact material and RGB agree, and execution evidence is saved.

Verification ID: `VER-PRES-BODY-EXAMPLE`

Verifies: [`SPEC-PRES-BODY`](#spec-pres-body), [`BKS-SC-PRES-ORDER`](#bks-sc-pres-order)

Owner: integration.forge

Test: **[TEST-PRES-BODY-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_presentation_native.py#L120)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_presentation_native.py::test_public_presentation_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-body-link" "Body link" "Forge native" "ok" "1 passed" >}}

Execute one explicitly annotated component and two linked copies.

**Acceptance criteria**

- One component and two occurrences are created; three distinct body names retain exact material, color, volume and mass.

Verification ID: `VER-PRES-BODY-LINK`

Verifies: [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership), [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots)

Owner: integration.forge

Test: **[TEST-PRES-BODY-LINK](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_presentation_native.py#L166)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_presentation_native.py::test_public_linked_component_presentation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-component-native" "Component native" "Forge native" "ok" "1 passed" >}}

Execute canonical nested, linked and independent component example, reopen and edit height.

**Acceptance criteria**

- Four definitions and exact linked identity; exactly three named material creations; nine closed bodies have independently expected placement, bounds, volume, density, mass and RGB before and after the edit.

Verification ID: `VER-PRES-COMPONENT-NATIVE`

Verifies: [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership), [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots), [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material), [`BKS-SC-PRES-PERSIST`](#bks-sc-pres-persist)

Owner: integration.forge

Test: **[TEST-PRES-COMPONENT-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_component_presentation_native.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_presentation_native.py::test_component_presentation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-component-conflict" "Component conflict" "Forge native" "ok" "1 passed" >}}

Execute two independent components with case-insensitive conflicting material densities.

**Acceptance criteria**

- ForgeError names the conflict, measure is empty and no backend geometry command is recorded.

Verification ID: `VER-PRES-COMPONENT-CONFLICT`

Verifies: [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material)

Owner: integration.forge

Test: **[TEST-PRES-COMPONENT-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_component_presentation_native.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_presentation_native.py::test_component_material_conflict_before_native_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-component-copy" "Component copy" "Forge native" "ok" "1 passed" >}}

Copy an explicitly annotated body within component defaults and override only its material.

**Acceptance criteria**

- Exactly Seed and Copied exist with equal 500 mm3 volumes, distinct requested density/material and common explicit RGB.

Verification ID: `VER-PRES-COMPONENT-COPY`

Verifies: [`SPEC-PRES-COPY`](#spec-pres-copy), [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots)

Owner: integration.forge

Test: **[TEST-PRES-COMPONENT-COPY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_component_presentation_native.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_presentation_native.py::test_component_copy_default_override | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-name-bounds" "Name bounds" "Frontend unit" "ok" "7 passed" >}}

Try empty, non-string and overlong material names and inspect accepted boundary values.

**Acceptance criteria**

- Invalid names are rejected and accepted names are normalized within the declared bounds.

Verification ID: `VER-PRES-NAME-BOUNDS`

Verifies: [`SPEC-PRES-VALUE`](#spec-pres-value)

Owner: unit.frontend

Test: **[TEST-PRES-NAME-BOUNDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_material_name_bounds.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;blank&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;bool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;max&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;min&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;none&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_material_name_bounds.py::test_material_name_bounds&#91;too-long&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-existing-conflict" "Existing conflict" "Forge native" "ok" "1 passed" >}}

Attempt to assign an authored material colliding with an existing incompatible or built-in native material.

**Acceptance criteria**

- Reject before native geometry edits; do not silently reuse the incompatible definition.

Verification ID: `VER-PRES-EXISTING-CONFLICT`

Verifies: [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material)

Owner: integration.forge

Test: **[TEST-PRES-EXISTING-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_component_presentation_native.py#L142)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_presentation_native.py::test_existing_document_material_conflict | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-bad-observation" "Bad observation" "Backend unit" "ok" "5 passed" >}}

Supply scripted native material/appearance assignment responses with wrong body, material or color.

**Acceptance criteria**

- Invalid response is rejected; no false successful assignment is recorded.

Verification ID: `VER-PRES-BAD-OBSERVATION`

Verifies: [`BKS-SC-PRES-OBSERVATION`](#bks-sc-pres-observation)

Owner: unit.backend

Test: **[TEST-PRES-BAD-OBSERVATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_presentation_observation.py#L28)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_presentation_observation.py::test_invalid_assignment_observation&#91;appearance-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_presentation_observation.py::test_invalid_assignment_observation&#91;color&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_presentation_observation.py::test_invalid_assignment_observation&#91;material-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_presentation_observation.py::test_invalid_assignment_observation&#91;material&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_presentation_observation.py::test_invalid_assignment_observation&#91;missing-look&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pres-immutable-factory" "Immutable factory" "Frontend unit" "ok" "1 passed" >}}

Chain material and named/hex appearance variants in both orders, then explicitly instantiate them and the original.

**Acceptance criteria**

- No roots are created by variant declaration; equivalent variants share exact identity, distinct colors remain separate and the original defaults remain unchanged.

Verification ID: `VER-PRES-IMMUTABLE-FACTORY`

Verifies: [`SPEC-PRES-IMMUTABLE-FACTORY`](#spec-pres-immutable-factory)

Owner: unit.frontend

Test: **[TEST-PRES-IMMUTABLE-FACTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_component_instances.py#L55)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_instances.py::test_variants_are_immutable_and_normalized | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-native" "Instance native" "Forge native" "ok" "1 passed" >}}

Instantiate a mirrored offset box twice, copy the rotated first occurrence and instantiate a distinct blue variant; save, reopen and edit shared height.

**Acceptance criteria**

- Four closed physical bodies occupy independently derived bounds and volumes with exact shared and separate definition memberships, RGB and material.

Verification ID: `VER-OCCURRENCE-INSTANCE-NATIVE`

Verifies: `SPEC-OCCURRENCE-INSTANCE`, `BKS-SC-OCCURRENCE-INSTANCE`, [`SPEC-PRES-IMMUTABLE-FACTORY`](#spec-pres-immutable-factory)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_component_instances_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_instances_native.py::test_fresh_mirrored_instances_and_variants | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PRES-VALUE`](#spec-pres-value) | Value | — |
| [`SPEC-PRES-BODY`](#spec-pres-body) | Body | — |
| [`SPEC-PRES-COPY`](#spec-pres-copy) | Copy | — |
| [`SPEC-PRES-COMPONENT`](#spec-pres-component) | Component | — |
| [`SPEC-PRES-SEAL`](#spec-pres-seal) | Seal | — |
| [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership) | Ownership | — |
| [`SPEC-PRES-FACTORY`](#spec-pres-factory) | Factory | — |
| [`SPEC-PRES-SCOPE`](#spec-pres-scope) | Scope | — |
| [`SPEC-PRES-IMMUTABLE-FACTORY`](#spec-pres-immutable-factory) | Immutable factory | — |
| [`BKS-SC-PRES-ORDER`](#bks-sc-pres-order) | Order | [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COPY`](#spec-pres-copy) |
| [`BKS-SC-PRES-ROOTS`](#bks-sc-pres-roots) | Roots | [`SPEC-PRES-COMPONENT`](#spec-pres-component), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership), [`SPEC-PRES-SCOPE`](#spec-pres-scope) |
| [`BKS-SC-PRES-MATERIAL`](#bks-sc-pres-material) | Material | [`SPEC-PRES-VALUE`](#spec-pres-value), [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COMPONENT`](#spec-pres-component) |
| [`BKS-SC-PRES-PERSIST`](#bks-sc-pres-persist) | Persist | [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COPY`](#spec-pres-copy), [`SPEC-PRES-OWNERSHIP`](#spec-pres-ownership) |
| [`BKS-SC-PRES-OBSERVATION`](#bks-sc-pres-observation) | Observation | [`SPEC-PRES-BODY`](#spec-pres-body), [`SPEC-PRES-COMPONENT`](#spec-pres-component) |

{{< /forge-details >}}

