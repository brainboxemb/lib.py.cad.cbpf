---
title: "Parameters"
---


## Reference {#modeling-api}

Snapshot: **step0125**

Qualified source: `5dceab306fd9cb5eb97d7a5c524d73a152922f3f`

Qualification: **passed**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Parameters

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

{{< forge-example-link "main" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.half/1.json)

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

{{< forge-example-link "main" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.midpoint/1.json)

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

{{< forge-example-link "main" "examples/parameter_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.num/1.json)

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

{{< forge-example-link "main" "examples/parameter_box/model.py" >}}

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

{{< forge-example-link "main" "examples/parameter_plate_function/model.py" >}}

**Dimensioned constant in native pattern count and spacing**

```python
from cbpf import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

{{< forge-example-link "main" "examples/dimensioned_constants/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.parameter/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.parameter/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44f92df8c65a615d9a9bfbecbe9f8e77028f4e70/current/step0125/api-examples/parameters.parameter/3.json)

