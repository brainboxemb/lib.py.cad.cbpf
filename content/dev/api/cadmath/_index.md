---
title: "CADMath"
---


## Reference {#modeling-api}

Snapshot: **step0136**

Qualified source: `5c8ce232722aed4d46582ffeeebe8c835f01517c`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### CADMath

#### cadmath.abs {#cadmath-abs}

**Function** — Return the magnitude, preserving the dimensional role.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", -4)
_result = cadmath.abs(value)
```

**Syntax**

```python
cadmath.abs(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Return the magnitude, preserving the dimensional role. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.abs/1.json)

#### cadmath.atan {#cadmath-atan}

**Function** — Return the inverse tangent of a unitless value in degrees.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.atan(value)
```

**Syntax**

```python
cadmath.atan(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Return the inverse tangent of a unitless value in degrees. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.atan/1.json)

#### cadmath.floor {#cadmath-floor}

**Function** — Round a unitless value down to an integer.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.floor(value)
```

**Syntax**

```python
cadmath.floor(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Round a unitless value down to an integer. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.floor/1.json)

#### cadmath.max {#cadmath-max}

**Function** — Return the largest of at least two compatible values.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.max(value, 8)
```

**Syntax**

```python
cadmath.max(*values)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Return the largest of at least two compatible values. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.max/1.json)

#### cadmath.min {#cadmath-min}

**Function** — Return the smallest of at least two compatible values.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.min(value, 8)
```

**Syntax**

```python
cadmath.min(*values)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Return the smallest of at least two compatible values. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.min/1.json)

#### cadmath.round {#cadmath-round}

**Function** — Round a unitless value to the nearest integer, with ties away from zero.

**Usage**

Round a unitless value to the nearest integer.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.round(value)
```

**Syntax**

```python
cadmath.round(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Round a unitless value to the nearest integer. Unlike Python's built-in round(), CADMath rounds 2.5 to 3 and -2.5 to -3. This matches the native expression evaluator. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.round/1.json)

#### cadmath.sqrt {#cadmath-sqrt}

**Function** — Return the square root of a unitless value.

**Usage**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.sqrt(value)
```

**Syntax**

```python
cadmath.sqrt(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Behavior and limitations**

Return the square root of a unitless value. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.

**Complete examples**

**Native mathematical dependencies**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

{{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/cadmath.sqrt/1.json)

