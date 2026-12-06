---
title: "Parameters"
---


# Modeling API

Snapshot: **step0030**

Qualified source: `047f54d816eb818309b077c073184a85047c73bf`

Qualification: **passed**

## Parameters

### half {#parameters-half}

This helper preserves symbolic parameter relationships when the input is symbolic.


```python
half(value)
```

**Usage**

Return half without flattening a dependency.

```python
from forge import half, Parameter

width_mm = Parameter("width_mm", 60)
_value = half(width_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Complete examples**

**Editable centered box**

```python
from forge import Box, Parameter, half, midpoint, pv

width_mm = 60
wall_mm = 3
inner_mm = width_mm - 2 * wall_mm
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = pv(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/api-examples/parameters.half/1.json)

### midpoint {#parameters-midpoint}

This helper preserves symbolic parameter relationships when the input is symbolic.


```python
midpoint(a, b)
```

**Usage**

Return the arithmetic mean of two scalars.

```python
from forge import midpoint, Parameter

width_mm = Parameter("width_mm", 60)
_value = midpoint(width_mm, 40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Scalar | — | Required | First numeric or symbolic scalar.  |
| b | Scalar | — | Required | Second numeric or symbolic scalar.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Complete examples**

**Editable centered box**

```python
from forge import Box, Parameter, half, midpoint, pv

width_mm = 60
wall_mm = 3
inner_mm = width_mm - 2 * wall_mm
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = pv(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/api-examples/parameters.midpoint/1.json)

### Parameter {#parameters-parameter}

Direct public numeric assignments in a model script loaded by Forge become named parameters. Use Parameter explicitly for programmatic construction or to control the name and unit. Expressions remain symbolic. A lowercase name is public; uppercase constants and leading underscores are not automatically published. Only geometry-reachable declarations become native parameters. Geometry uses canonical mm and degrees; an explicit display unit or suffix (mm, cm, m, in, ft, deg, rad) is retained in the native parameter table. A numeric declaration uses its declared unit, whereas arithmetic literals in dimensional expressions are canonical mm or degrees. pv() returns the canonical value. Unitless scaling factors use an empty unit.


```python
Parameter(name, value, *, unit=None)
```

**Usage**

Declare an editable length explicitly.

```python
from forge import Box, Parameter

width_mm = Parameter("width_mm", 60)
Box(width_mm, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Public identifier.  |
| value | Scalar | — | Required | Numeric default or symbolic dependency.  |
| unit | str &#124; None | — | None | Explicit unit or infer from suffix and use.  |

**Returns:** Parameter. Named symbolic scalar, not a native geometry object.

**Complete examples**

**Editable centered box**

```python
from forge import Box, Parameter, half, midpoint, pv

width_mm = 60
wall_mm = 3
inner_mm = width_mm - 2 * wall_mm
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = pv(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/api-examples/parameters.parameter/1.json)

### pv {#parameters-pv}

Use pv() for Python control flow or an intentional concrete snapshot. A native CAD edit never reruns Python. Forge reports pv-only or mixed native and concrete uses.


```python
pv(value)
```

**Usage**

Read the current numeric value explicitly.

```python
from forge import pv, Parameter

width_mm = Parameter("width_mm", 60)
_value = pv(width_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

**Returns:** int &#124; float. Concrete Python numeric value.

**Complete examples**

**Editable centered box**

```python
from forge import Box, Parameter, half, midpoint, pv

width_mm = 60
wall_mm = 3
inner_mm = width_mm - 2 * wall_mm
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = pv(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0030/api-examples/parameters.pv/1.json)

