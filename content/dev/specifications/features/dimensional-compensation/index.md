---
title: "Parametric dimensional compensation"
sidebar:
  exclude: true
excludeSearch: true
---

Define a reusable dimensional correction per affected side.

Snapshot **step0185** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Editable compensated dimensions

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-compensation-arithmetic" "Explicit signed per-side correction" >}} | Compute fixed plus relative times nominal, clamp to optional finite lower and upper per-side bounds, then add or subtract one or two times the correction. Reject invalid policy values, inverted bounds, nonfinite scalars and invalid side counts. Do not select CAD faces or imply a physical manufacturing tolerance.  |
| {{< forge-anchor "spec-compensation-dependencies" "Preserve editable dimensions" >}} | Retain symbolic nominal and explicit correction dependencies with canonical length arithmetic. Do not publish additional editable parameters or replace expressions with initial numeric values.  |
| {{< forge-anchor "spec-compensation-properties" "Explicit immutable component profile" >}} | Bind a selected typed profile only to an opted-in class before build. Replace the complete profile or one selected field without mutating another variant. Equal effective properties permit linked definition reuse; different compensation requires independent geometry. Do not inherit implicitly into children or add native parameters. Preserve existing material and appearance precedence and ordinary class fields.  |
| {{< forge-anchor "spec-compensation-application" "Explicit application to mating dimensions" >}} | Authors can use the scalar API in ordinary models to allocate a single functional clearance and separate process corrections, including converting a normal gap to an axis-specific correction for straight mating flanks. No automatic geometric offset or joiner primitive.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Qualification: **passed (adopted)**

### Parameters

#### Compensation {#parameters-compensation}

Define a fixed or proportional correction for a manufactured dimension, for example to allow clearance between mating parts.

The correction per side is fixed + relative × nominal. Optional minimum and maximum values limit the result before it is applied to a dimension. All four settings must be finite numeric constants; negative values are allowed. If both bounds are supplied, the minimum must not exceed the maximum.

For example, Compensation(fixed=0.1) gives a correction of 0.1 mm per side. Compensation(relative=0.005, minimum=0.15) gives 0.5% of the nominal size, but never less than 0.15 mm per side.

Call the correction directly with a nominal dimension, or use grow and shrink to apply it. The correction does not change global printer settings or automatically modify geometry.


```python
Compensation(fixed=0, relative=0, minimum=None, maximum=None)
```

**Usage**

Define a reusable dimensional correction per affected side.

```python
from cbpf import Compensation

PRINT = Compensation(fixed=0.1)
SLIDE = Compensation(relative=0.005, minimum=0.15)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| fixed | float | — | 0 | Fixed correction in mm per side.  |
| relative | float | — | 0 | Dimensionless fraction of nominal length.  |
| minimum | float &#124; None | — | None | Optional lower correction bound in mm per side.  |
| maximum | float &#124; None | — | None | Optional upper correction bound in mm per side.  |

**Returns:** Compensation. A reusable correction definition.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/parameters.compensation/1.json)

#### grow {#parameters-grow}

Return nominal + faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, grow(10, 0.1) returns 10.2 mm. A negative correction decreases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.


```python
grow(nominal, corr, *, faces=2)
```

**Usage**

Increase a dimension by a correction per affected side.

```python
from cbpf import Compensation, grow

PRINT = Compensation(fixed=0.1)
_size = grow(10, PRINT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/parameters.grow/1.json)

#### shrink {#parameters-shrink}

Return nominal − faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, shrink(10, 0.1) returns 9.8 mm. A negative correction increases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.


```python
shrink(nominal, corr, *, faces=2)
```

**Usage**

Decrease a dimension by a correction per affected side.

```python
from cbpf import Compensation, shrink

PRINT = Compensation(fixed=0.1)
_size = shrink(10, PRINT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/parameters.shrink/1.json)

### Components

#### ComponentProperties {#components-component-properties}

Create an immutable profile of component properties. Declare properties = ComponentProperties() on a decorated model class to opt in.

**Variants.** Factory with_properties(profile) replaces all fields. with_material, with_appearance and with_compensation each replace only one property and retain the other fields.

**Geometry and appearance.** Material and appearance retain their normal presentation behavior. Compensation is a per-side dimensional correction that affects only dimensions explicitly adjusted in build(). It does not automatically modify geometry, propagate to children or introduce a CAD parameter. Omit compensation for zero correction.


```python
ComponentProperties(*, material=None, appearance=None, compensation=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR &#124; None | — | None | Default physical material, or None.  |
| appearance | str &#124; None | — | None | Opaque RGB or Red/Blue, or None.  |
| compensation | Compensation &#124; None | — | None | Per-side policy; None means no correction.  |

**Returns:** ComponentProperties. Immutable complete component profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_properties/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_properties/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_properties/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.component-properties/1.json)

#### component {#components-decorator}

Decorate a model class with component. Calling the decorated class creates a fresh component definition. In build(), create local geometry and return None to retain independent roots, or return the single locally authored final Shape.

**Model parameters.** When a factory call is explicitly selected as the model root, its reachable public numeric constructor arguments or plain class fields become editable inputs. This works for local classes, imported classes, qualified module calls and import aliases. The root binding is retained through supported presentation and property variants. Helper and child calls outside that selected root keep numeric inputs fixed; existing parameter expressions retain their dependencies. Inherited class fields are resolved without modifying the class. Explicit Parameter inputs can expose independent child dimensions.

**Create-time choices.** Python Enum and IntEnum members retain their identity in defaults, overrides and constructors. Only the chosen branch creates geometry. An enum choice does not create an editable CAD parameter.

**Names.** The optional decorator name sets the component definition name. The name supplied when calling the factory labels its occurrence.

**Independent and linked definitions.** Ordinary Part() calls create separate definitions. Use Part.instance() to reuse a compatible definition within one owning context. Repeated compatible instance calls start each occurrence at the origin with no rotation. In contrast, copy() starts at the source occurrence's pose.

Reuse depends on literal types, defaults, immutable tuples, enums, presentation properties and the identities of parameter bindings. Mutable or custom arguments and variadic constructors are not supported for instance reuse. An explicitly selected model = Part.instance(...) root also retains editable parameter binding, including imported and variant factories. That editable root is independent of earlier fixed instances.

**Property profiles.** Declare properties = ComponentProperties() on the class to opt in. In build(), read self.properties.compensation and explicitly apply grow or shrink to the dimensions requiring correction. with_properties(profile) replaces the entire profile; with_compensation(policy) changes only the correction. The other with_* methods retain the remaining fields.

The selected profile is bound after __init__ and before build(). Property variants assigned to model or called as a direct factory chain retain standalone root parameter binding. A class that has not opted in can use grouped presentation but cannot select a nonzero compensation policy. Compensation does not automatically alter geometry, propagate to children or create additional CAD parameters.

**Presentation variants.** The factory methods with_material(Material) and with_appearance(color) return new callable variants without building geometry or changing the original. Colors accept opaque #RRGGBB and the names Red and Blue without case sensitivity. Distinct presentation variants create distinct definitions. These factory methods do not change the behavior of presentation methods on completed components.


```python
component(cls=None, *, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type &#124; None | — | None | Model class with build().  |
| name | str &#124; None | — | None | Optional definition name.  |

**Returns:** Component. The decorator returns a factory; calling it returns a completed Component.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.decorator/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.decorator/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/components.decorator/3.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Reuse native scalar expressions {#bks-sc-compensation}

Lower existing arithmetic and min/max expressions through the existing native scalar translator. Verify native geometry across clamp thresholds and saved document edits without Python replay or replacement geometry. 

Realizes: [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies)

{{< /forge-details >}}

## Verification evidence

**11 verification obligations** · 4 functional specifications · 1 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-compensation-arithmetic" "Per-side signed arithmetic" "Frontend unit" "ok" "14 passed" >}}

Compare literal results with independent numerical expectations.

**Acceptance criteria**

- Fixed, relative, combined, one-sided and two-sided corrections match expected values.
- Lower and upper bounds apply before multiplication, including equality at the thresholds.

Verification ID: `VER-COMPENSATION-ARITHMETIC`

Verifies: [`SPEC-COMPENSATION-ARITHMETIC`](#spec-compensation-arithmetic), `parameters.compensation`, `parameters.grow`, `parameters.shrink`

Owner: unit.frontend

Test: **[TEST-COMPENSATION-ARITHMETIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_compensation.py#L32)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;0-0.1-2-0.2--0.2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10--0.1-1-9.9-10.1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10-policy0-2-10-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10-policy1-2-10.2-9.8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10-policy10-2-10.4-9.6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10-policy4-2-10.3-9.7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;10-policy9-2-10.1-9.9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;100-policy11-2-100.6-99.4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;100-policy2-2-101-99&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;100-policy7-2-100.4-99.6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;20-policy3-1-20.2-19.8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;30-policy5-2-30.3-29.7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;40-policy6-2-40.4-39.6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_compensation_arithmetic&#91;40-policy8-2-40.4-39.6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-invalid" "Reject invalid compensation inputs" "Frontend unit" "ok" "18 passed" >}}

Exercise invalid policy fields, scalar inputs and side counts.

**Acceptance criteria**

- Invalid inputs raise structured Forge diagnostics before geometry creation.

Verification ID: `VER-COMPENSATION-INVALID`

Verifies: [`SPEC-COMPENSATION-ARITHMETIC`](#spec-compensation-arithmetic)

Owner: unit.frontend

Test: **[TEST-COMPENSATION-POLICY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_compensation.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_policy&#91;kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

Test: **[TEST-COMPENSATION-FACES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_compensation.py#L65)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;1.0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_faces&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

Test: **[TEST-COMPENSATION-SCALAR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_compensation.py#L78)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_compensation.py::test_invalid_scalar&#91;10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_scalar&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_scalar&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_scalar&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_compensation.py::test_invalid_scalar&#91;value4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-dependencies" "Preserve scalar dependencies and dimensional roles" "Frontend unit" "ok" "1 passed" >}}

Construct neutral Box intent from two independent inputs.

**Acceptance criteria**

- Exactly the two original length parameters remain.
- Both corrected values retain their symbolic arithmetic.

Verification ID: `VER-COMPENSATION-DEPENDENCIES`

Verifies: [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies)

Owner: unit.frontend

Test: **[TEST-COMPENSATION-DEPENDENCIES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_compensation.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_compensation.py::test_symbolic_policy_and_explicit_scalar_keep_dependencies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-lowering" "Preserve bounded native expressions" "Backend unit" "ok" "1 passed" >}}

Lower independent neutral scalar trees with fixed clamp bounds and a separate correction.

**Acceptance criteria**

- Exact native expressions retain the nominal, correction and dimensional roles.

Verification ID: `VER-COMPENSATION-LOWERING`

Verifies: [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: unit.backend

Test: **[TEST-COMPENSATION-LOWERING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/backend/solidcraft/test_compensation_lowering.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_compensation_lowering.py::test_bounded_compensation_native_expression | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-source" "Compile exact compensation example" "Source integration" "ok" "1 passed" >}}

Compile the documented source and compare with independent expected IR.

**Acceptance criteria**

- Exact bounded expression and single original parameter match the authored oracle.

Verification ID: `VER-COMPENSATION-SOURCE`

Verifies: [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies)

Owner: integration.source

Test: **[TEST-COMPENSATION-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_compensation_source.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_compensation_source.py::test_compensation_example_preserves_exact_ir | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-sc-native" "Native saved compensation edits" "Forge native" "ok" "1 passed" >}}

Execute the public example, save and reopen, edit the original nominal across both clamp thresholds.

**Acceptance criteria**

- Initial length and width are 10.3 and 9.8 mm.
- At nominal 35 mm length is 35.35 mm and width is 34.8 mm.
- At nominal 60 mm length is 60.4 mm and width is 59.8 mm.
- Return to original nominal restores measured geometry, with one editable user parameter.

Verification ID: `VER-COMPENSATION-SC-NATIVE`

Verifies: [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies), [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: integration.forge

Test: **[TEST-COMPENSATION-SC-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_compensation_native.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_compensation_native.py::test_compensation_native_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-properties" "Explicit profile selection and instance identity" "Source integration" "ok" "9 passed" >}}

Compile opted-in and legacy model variants and inspect independent neutral dimensions and occurrence identities.

**Acceptance criteria**

- Default width is 10 mm; compensated width is 9.8 mm; other dimensions stay 6 and 4 mm.
- Grouped and chained equivalent profiles reuse one definition, unequal corrections create independent definitions.
- Whole profile replacement clears presentation defaults; no implicit child inheritance.
- Standalone variant preserves one editable nominal; policy is not a native parameter.

Verification ID: `VER-COMPENSATION-PROPERTIES`

Verifies: [`SPEC-COMPENSATION-PROPERTIES`](#spec-compensation-properties), `components.component-properties`

Owner: integration.source

Test: **[TEST-COMPENSATION-PROPERTIES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_component_property_profile | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L36)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_variant_identity_and_full_replacement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-ROOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_direct_variant_root&#91;PRINTED = Pin.with_compensation(Compensation(fixed=0.1))\nmodel = PRINTED()&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |
| tests/integration/source/test_component_properties_source.py::test_direct_variant_root&#91;model = Pin.with_compensation(Compensation(fixed=0.1))()&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |
| tests/integration/source/test_component_properties_source.py::test_direct_variant_root&#91;model = Pin.with_compensation(Compensation(fixed=0.1)).instance()&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-LEGACY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L93)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_legacy_properties_and_non_opted_in_rejection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-CHILD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L116)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_child_does_not_inherit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-CONSTRUCTOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L138)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_constructor_profile_defaults_and_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

Test: **[TEST-PROFILE-SHADOW](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/source/test_component_properties_source.py#L166)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_component_properties_source.py::test_constructor_cannot_shadow_typed_profile | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-properties-native" "Native component profile saved edits" "Forge native" "ok" "1 passed" >}}

Execute the standalone profile example, save and reopen, edit and restore the nominal while measuring geometry, material and appearance.

**Acceptance criteria**

- Compensated widths are 9.8, 19.8 and 9.8 mm for nominal 10, 20 and 10 mm.
- Unselected dimensions remain 6 and 4 mm; density is 1.27 g/cm3; color is
- Exactly one original editable parameter remains and restored geometry survives reopen.

Verification ID: `VER-COMPENSATION-PROPERTIES-NATIVE`

Verifies: [`SPEC-COMPENSATION-PROPERTIES`](#spec-compensation-properties), [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: integration.forge

Test: **[TEST-COMPENSATION-PROPERTIES-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_compensation_native.py#L73)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_compensation_native.py::test_component_profile_native | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-pin-socket" "Explicit mating clearance budget" "Forge native" "ok" "1 passed" >}}

Execute the pen and socket example, inspect the native cylindrical wall and volumes, then edit and restore nominal after reopen.

**Acceptance criteria**

- At 10 mm nominal pin and bore are 9.9 and 10.5 mm; at 12 mm they are 11.9 and 12.5 mm.
- Radial gap is 0.30 mm, of which 0.15 mm is functional and the rest process correction.
- Unselected outer dimensions and one editable nominal remain.

Verification ID: `VER-COMPENSATION-PIN-SOCKET`

Verifies: [`SPEC-COMPENSATION-APPLICATION`](#spec-compensation-application), [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: integration.forge

Test: **[TEST-COMPENSATION-PIN-SOCKET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_compensation_native.py#L126)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_compensation_native.py::test_pin_socket_clearance | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-dovetail" "Straight-flank normal clearance" "Forge native" "ok" "1 passed" >}}

Inspect actual native flank planes, body bounds and analytic volumes before and after saved clearance edits.

**Acceptance criteria**

- Both mating flank planes have slope 0.5 and perpendicular gap 0.2, 0, 0.4 and 0.2 mm through native edits.
- Rail is unchanged, outer socket dimensions and groove depth stay fixed.
- Both closed bodies agree with independent analytic volumes.

Verification ID: `VER-COMPENSATION-DOVETAIL`

Verifies: [`SPEC-COMPENSATION-APPLICATION`](#spec-compensation-application), [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: integration.forge

Test: **[TEST-COMPENSATION-DOVETAIL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_compensation_native.py#L165)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_compensation_native.py::test_dovetail_perpendicular_clearance | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-compensation-invalid-edit" "Invalid compensated dimensions fail native execution" "Forge native" "ok" "1 passed" >}}

Edit an initially valid shrink expression to a zero width during execution.

**Acceptance criteria**

- Execution fails, and measurement and save cannot expose invalid geometry.

Verification ID: `VER-COMPENSATION-INVALID-EDIT`

Verifies: [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies), [`BKS-SC-COMPENSATION`](#bks-sc-compensation)

Owner: integration.forge

Test: **[TEST-COMPENSATION-INVALID-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_compensation_native.py#L206)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_compensation_native.py::test_compensation_invalid_native_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-COMPENSATION-ARITHMETIC`](#spec-compensation-arithmetic) | Explicit signed per-side correction | — |
| [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies) | Preserve editable dimensions | — |
| [`SPEC-COMPENSATION-PROPERTIES`](#spec-compensation-properties) | Explicit immutable component profile | — |
| [`SPEC-COMPENSATION-APPLICATION`](#spec-compensation-application) | Explicit application to mating dimensions | — |
| [`BKS-SC-COMPENSATION`](#bks-sc-compensation) | Reuse native scalar expressions | [`SPEC-COMPENSATION-DEPENDENCIES`](#spec-compensation-dependencies) |

{{< /forge-details >}}

