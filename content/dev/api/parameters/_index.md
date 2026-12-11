---
title: "Parameters"
---


## Reference {#modeling-api}

Step: **step0137** · Qualification: **passed (adopted)**

Source revision: `baad72d8a62ee4a0f1914187513fd92164027bba`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#parameters}

#### Compensation {#parameters-compensation}

**Constructor** — Define a reusable dimensional correction per affected side.

**Usage**

```python
from cbpf import Compensation

PRINT = Compensation(fixed=0.1)
SLIDE = Compensation(relative=0.005, minimum=0.15)
```

**Syntax**

```python
Compensation(fixed=0, relative=0, minimum=None, maximum=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| fixed | float | — | 0 | Fixed correction in mm per side.  |
| relative | float | — | 0 | Dimensionless fraction of nominal length.  |
| minimum | float &#124; None | — | None | Optional lower correction bound in mm per side.  |
| maximum | float &#124; None | — | None | Optional upper correction bound in mm per side.  |

**Returns:** Compensation. A reusable correction definition.

**Behavior and limitations**

Define a fixed or proportional correction for a manufactured dimension, for example to allow clearance between mating parts.

The correction per side is fixed + relative × nominal. Optional minimum and maximum values limit the result before it is applied to a dimension. All four settings must be finite numeric constants; negative values are allowed. If both bounds are supplied, the minimum must not exceed the maximum.

For example, Compensation(fixed=0.1) gives a correction of 0.1 mm per side. Compensation(relative=0.005, minimum=0.15) gives 0.5% of the nominal size, but never less than 0.15 mm per side.

Call the correction directly with a nominal dimension, or use grow and shrink to apply it. The correction does not change global printer settings or automatically modify geometry.

{{< forge-details "Complete examples" >}}

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< /forge-details >}}

**Editable compensated dimensions:** {{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.compensation/1.json)

{{< /forge-details >}}

#### grow {#parameters-grow}

**Function** — Increase a dimension by a correction per affected side.

**Usage**

```python
from cbpf import Compensation, grow

PRINT = Compensation(fixed=0.1)
_size = grow(10, PRINT)
```

**Syntax**

```python
grow(nominal, corr, *, faces=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Behavior and limitations**

Return nominal + faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, grow(10, 0.1) returns 10.2 mm. A negative correction decreases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.

{{< forge-details "Complete examples" >}}

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< /forge-details >}}

**Editable compensated dimensions:** {{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.grow/1.json)

{{< /forge-details >}}

#### half {#parameters-half}

**Function** — Return half of a dimension or numeric value.

**Usage**

```python
from cbpf import half, Parameter

width_mm = Parameter("width_mm", 60)
_value = half(width_mm)
```

**Syntax**

```python
half(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Behavior and limitations**

Divide the input by two. For example, half(60) returns 30. The result retains the input's unit and any parameter dependency.

Use this function when calculating a radius, half-width or other symmetric dimension from an editable parameter.

{{< forge-details "Complete examples" >}}

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

{{< /forge-details >}}

**Editable centered box:** {{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.half/1.json)

{{< /forge-details >}}

#### midpoint {#parameters-midpoint}

**Function** — Return the arithmetic mean of two values.

**Usage**

```python
from cbpf import midpoint, Parameter

width_mm = Parameter("width_mm", 60)
_value = midpoint(width_mm, 40)
```

**Syntax**

```python
midpoint(a, b)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Scalar | — | Required | First numeric or symbolic scalar.  |
| b | Scalar | — | Required | Second numeric or symbolic scalar.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Behavior and limitations**

Calculate (a + b) / 2. For example, midpoint(20, 60) returns 40. The values must have compatible units.

Use this function to locate a point halfway between two coordinates or dimensions. Parameter dependencies are retained.

{{< forge-details "Complete examples" >}}

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

{{< /forge-details >}}

**Editable centered box:** {{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.midpoint/1.json)

{{< /forge-details >}}

#### num {#parameters-num}

**Function** — Read the current numeric value of an expression.

**Usage**

```python
from cbpf import num, Parameter

width_mm = Parameter("width_mm", 60)
_value = num(width_mm)
print(_value)
```

**Syntax**

```python
num(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** int &#124; float. The current value as an ordinary Python number.

**Behavior and limitations**

Evaluate a parameter or expression and return an ordinary Python int or float. Lengths are returned in millimeters and angles in degrees, regardless of the parameter's display unit.

Use num when a concrete value is required for Python control flow, comparisons or an intentional snapshot. The original expression is unchanged, but the returned number no longer depends on the parameter. Editing a parameter in a saved SolidCraft model does not rerun Python. Forge reports parameters used only as numeric snapshots or used in both forms.

When loading a model script, assign a snapshot to a name beginning with an underscore or to an uppercase name without a unit suffix. A public numeric module assignment can otherwise create a new independent parameter. An uppercase name with a recognized dimensional suffix creates a fixed dimensioned constant instead.

{{< forge-details "Complete examples" >}}

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

{{< /forge-details >}}

**Editable centered box:** {{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.num/1.json)

{{< /forge-details >}}

#### Parameter {#parameters-parameter}

**Constructor** — Declare a named model parameter or dependent dimension.

**Usage**

```python
from cbpf import Box, Parameter

width_mm = Parameter("width_mm", 60)
Box(width_mm, 40, 10)
```

**Syntax**

```python
Parameter(name, value, *, unit=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Name used in the model parameter table.  |
| value | Scalar | — | Required | Initial numeric value or expression based on other parameters.  |
| unit | str &#124; None | — | None | Display unit; if omitted, infer it from the name or use.  |

**Returns:** Parameter. A named scalar parameter or dependent expression.

**Behavior and limitations**

Use Parameter to give a number or mathematical expression a name in the model. A numeric value defines an input dimension. A value calculated from other parameters defines a named dependent expression. Only parameters used by the geometry or its dependencies appear in the CAD parameter table.

**Automatic declarations.** When Forge loads a model script, direct public numeric assignments at module level become parameters. For example, width_mm = 60 declares an editable length. Assigning a mathematical expression retains its dependencies but does not automatically give the expression a new parameter name. Assigning an existing Parameter does not create another parameter. Use Parameter explicitly for a named dependent dimension or when constructing models programmatically.

**Constants and temporary variables.** Names beginning with an underscore and uppercase names are not automatically published as parameters. An uppercase module constant with a recognized length or angle suffix, such as PITCH_MM = 100, retains its unit as a fixed dimension. Suffix matching is case-insensitive. Uppercase constants without a dimensional suffix remain ordinary Python values. These constants can also be used inside functions and classes. Local variables and class attributes are not automatically converted to parameters.

**Units.** Lengths are calculated in millimeters and angles in degrees. Supported display units are mm, cm, m, in, ft, deg and rad. A numeric declaration uses its specified or inferred unit. Numeric literals in dimensional arithmetic use millimeters or degrees, not the display unit of another operand. Use an empty unit for a dimensionless factor. The num function returns the current value in millimeters or degrees.

**Function-based models.** When a plain Python function is selected by model = function(...), its public numeric arguments become parameters, including defaults and overrides. This works for local functions, imported functions, aliases and qualified module calls, including supported presentation chains. Existing symbolic arguments retain their original identities and expressions. Forge's own modeling functions retain their documented argument behavior.

Helper calls outside the selected model, local assignments, bare calls and assignments inside imported modules remain ordinary Python. No special import syntax is needed.

**Components.** An explicitly selected local or imported class decorated with @component also exposes its public numeric constructor inputs or fields. Calls that construct child components retain their literal defaults and passed expressions. Use an explicit Parameter for an independent dimension inside a child component.

{{< forge-details "Complete examples" >}}

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Function-based editable plate**

```python
from cbpf import Circle2D, Rectangle2D, Sketch


def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8, offset_mm=-10):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm).move(x=offset_mm)
    return sketch.extrude(height_mm)


model = plate()
```

**Fixed dimension used for pattern count and spacing**

```python
from cbpf import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

{{< /forge-details >}}

**Editable centered box:** {{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

**Function-based editable plate:** {{< forge-example-link "dev" "examples/parameter_plate_function/model.py" >}}

**Fixed dimension used for pattern count and spacing:** {{< forge-example-link "dev" "examples/dimensioned_constants/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.parameter/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.parameter/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.parameter/3.json)

{{< /forge-details >}}

#### shrink {#parameters-shrink}

**Function** — Decrease a dimension by a correction per affected side.

**Usage**

```python
from cbpf import Compensation, shrink

PRINT = Compensation(fixed=0.1)
_size = shrink(10, PRINT)
```

**Syntax**

```python
shrink(nominal, corr, *, faces=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Behavior and limitations**

Return nominal − faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, shrink(10, 0.1) returns 9.8 mm. A negative correction increases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.

{{< forge-details "Complete examples" >}}

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< /forge-details >}}

**Editable compensated dimensions:** {{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/parameters.shrink/1.json)

{{< /forge-details >}}

