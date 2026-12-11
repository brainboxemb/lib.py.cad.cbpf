---
title: "CADMath"
---


## Reference {#modeling-api}

Step: **step0137** · Qualification: **passed (adopted)**

Source revision: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#cadmath}

#### cadmath.abs {#cadmath-abs}

**Function** — Return the absolute value of a scalar.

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
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Return the nonnegative magnitude of a number or parameter. For example, cadmath.abs(-4) returns 4. The result retains the input's unit.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.abs/1.json)

{{< /forge-details >}}

#### cadmath.atan {#cadmath-atan}

**Function** — Return the inverse tangent in degrees.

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
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Calculate the inverse tangent of a dimensionless value. The result is an angle in degrees, not radians. For example, cadmath.atan(1) returns 45 degrees. This is useful for calculating a draft angle from a ratio of two lengths.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.atan/1.json)

{{< /forge-details >}}

#### cadmath.floor {#cadmath-floor}

**Function** — Round a dimensionless value down to an integer.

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
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Return the greatest integer that is less than or equal to the input. For example, cadmath.floor(3.8) returns 3 and cadmath.floor(-3.2) returns -4.

The input must be dimensionless. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.floor/1.json)

{{< /forge-details >}}

#### cadmath.max {#cadmath-max}

**Function** — Return the largest of two or more values.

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

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Compare at least two scalar values and return the largest. All values must have compatible units. For example, cadmath.max(4, 8) returns 8.

Use this function to maintain a minimum design dimension or clearance when a parameter changes. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.max/1.json)

{{< /forge-details >}}

#### cadmath.min {#cadmath-min}

**Function** — Return the smallest of two or more values.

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

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Compare at least two scalar values and return the smallest. All values must have compatible units. For example, cadmath.min(4, 8) returns 4.

Use this function to limit a calculated dimension to a maximum value. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.min/1.json)

{{< /forge-details >}}

#### cadmath.round {#cadmath-round}

**Function** — Round a dimensionless value to the nearest integer.

**Usage**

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
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Round to the nearest integer, with exact halfway values rounded away from zero. For example, 2.5 becomes 3 and -2.5 becomes -3. This differs from Python's built-in round function.

The input must be dimensionless. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.round/1.json)

{{< /forge-details >}}

#### cadmath.sqrt {#cadmath-sqrt}

**Function** — Return the square root of a dimensionless value.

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
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Behavior and limitations**

Calculate the nonnegative square root of a nonnegative dimensionless value. For example, cadmath.sqrt(9) returns 3. Negative values are invalid.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.

{{< forge-details "Complete examples" >}}

**Mathematical relationships between parameters**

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

{{< /forge-details >}}

**Mathematical relationships between parameters:** {{< forge-example-link "dev" "examples/parameter_math/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/cadmath.sqrt/1.json)

{{< /forge-details >}}

