---
title: "Parameters"
---


## Reference {#modeling-api}

Snapshot: **step0133**

Qualified source: `0f25d5ce07380a1c4ed42c1f99cf766c1d7e769f`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Parameters

#### Compensation {#parameters-compensation}

**Constructor** — Define a reusable signed per-side correction.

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
| fixed | float | — | 0 | Fixed correction in canonical mm per side.  |
| relative | float | — | 0 | Dimensionless fraction of nominal length.  |
| minimum | float &#124; None | — | None | Optional lower correction bound in mm per side.  |
| maximum | float &#124; None | — | None | Optional upper correction bound in mm per side.  |

**Returns:** Compensation. Reusable immutable policy.

**Behavior and limitations**

Immutable policy: fixed plus relative times nominal, clamped to optional per-side bounds. Signed values allowed. All policy fields are finite literal numbers; omitted bounds use None. The policy can be called with a scalar nominal to obtain its per-side correction. It does not set a global printer tolerance.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.compensation/1.json)

#### grow {#parameters-grow}

**Function** — Add a per-side correction to a chosen dimension.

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
| nominal | Scalar | — | Required | Nominal numeric or symbolic dimension.  |
| corr | Compensation &#124; Scalar | — | Required | Signed scalar correction per side or reusable policy.  |
| faces | int | — | 2 | One or two affected sides. Two for overall width or diameter.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Apply an explicit signed correction without choosing geometry faces, changing anchors or offsetting a contour. Preserve scalar dependencies; clamp a policy correction before multiplying by the number of sides. A negative correction reverses the direction. Geometry validity remains with the geometry constructor.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.grow/1.json)

#### half {#parameters-half}

**Function** — Return half without flattening a dependency.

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
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Behavior and limitations**

This helper preserves symbolic parameter relationships when the input is symbolic.

**Complete examples**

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

{{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.half/1.json)

#### midpoint {#parameters-midpoint}

**Function** — Return the arithmetic mean of two scalars.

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

This helper preserves symbolic parameter relationships when the input is symbolic.

**Complete examples**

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

{{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.midpoint/1.json)

#### num {#parameters-num}

**Function** — Read the current numeric value explicitly.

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
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

**Returns:** int &#124; float. Concrete Python numeric value.

**Behavior and limitations**

Use num() for Python control flow or an intentional concrete snapshot. The result is a plain Python number in canonical mm/degrees; it has no symbolic dependency. The input parameter is not modified. A native CAD edit never reruns Python. Forge reports concrete-only or mixed uses. Assign to a leading-underscore or uppercase name to avoid declaring a new, independent automatic parameter. Use an unsuffixed uppercase name or a leading underscore for a plain snapshot; an uppercase name with a dimension suffix binds a new non-editable dimensioned literal in module scope.

**Complete examples**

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

{{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.num/1.json)

#### Parameter {#parameters-parameter}

**Constructor** — Declare an explicit named scalar.

**Usage**

Declare an editable length explicitly.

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
| name | str | — | Required | Public identifier.  |
| value | Scalar | — | Required | Numeric default or symbolic dependency.  |
| unit | str &#124; None | — | None | Explicit unit or infer from suffix and use.  |

**Returns:** Parameter. Named symbolic scalar, not a native geometry object.

**Behavior and limitations**

Direct public numeric assignments in a model script loaded by Forge become named input parameters. A symbolic right-hand side remains an unnamed expression; assigning an existing Parameter does not create an alias in the native table. Use Parameter explicitly to publish a named dependent expression, or for programmatic construction. Leading underscores suppress automatic publication, not symbolic dependencies. A lowercase name is public; uppercase constants and leading underscores are not automatically published. Only geometry-reachable declarations become native parameters. Direct uppercase numeric module assignments with a recognized length or angle suffix (for example PITCH_MM = 100) retain their unit as non-editable literals, never as native parameters. Suffix matching ignores case; unsuffixed or unitless uppercase constants remain plain Python values. Module constants can be used inside functions and classes; automatic wrapping of local variables and class attributes is not part of this contract. Geometry uses canonical mm and degrees; an explicit display unit or suffix (mm, cm, m, in, ft, deg, rad) is retained in the native parameter table. A numeric declaration uses its declared unit, whereas arithmetic literals in dimensional expressions are canonical mm or degrees. num() returns the canonical value. Unitless scaling factors use an empty unit. A plain Python model function explicitly selected by model = function(...) has its public numeric arguments bound once, including defaults and overrides. Local functions, direct imports, aliases and qualified module calls use the same binding, including supported presentation chains. Forge library primitives retain their existing argument semantics. Symbolic arguments retain their existing identity or expression rather than creating named dependent declarations. Helper calls outside the selected root, local assignments, bare calls and imported module assignments stay ordinary Python; no special import syntax is needed. An explicitly selected local or imported @component class also exposes its public numeric constructor inputs or class fields. Ordinary child calls retain literal defaults and passed symbolic inputs; use an explicit named Parameter for an independent child-local dimension.

**Complete examples**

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

{{< forge-example-link "dev" "examples/parameter_box/model.py" >}}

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

{{< forge-example-link "dev" "examples/parameter_plate_function/model.py" >}}

**Dimensioned constant in native pattern count and spacing**

```python
from cbpf import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

{{< forge-example-link "dev" "examples/dimensioned_constants/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.parameter/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.parameter/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.parameter/3.json)

#### shrink {#parameters-shrink}

**Function** — Subtract a per-side correction from a chosen dimension.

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
| nominal | Scalar | — | Required | Nominal numeric or symbolic dimension.  |
| corr | Compensation &#124; Scalar | — | Required | Signed scalar correction per side or reusable policy.  |
| faces | int | — | 2 | One or two affected sides. Two for overall width or diameter.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Apply an explicit signed correction without choosing geometry faces, changing anchors or offsetting a contour. Preserve scalar dependencies; clamp a policy correction before multiplying by the number of sides. A negative correction reverses the direction. Geometry validity remains with the geometry constructor.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

{{< forge-example-link "dev" "examples/dimensional_compensation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/abd09ba9e8ad3836e99c39f09c0cf81965be845d/current/step0133/api-examples/parameters.shrink/1.json)

