---
title: "Boolean operations"
---


# Modeling API

Snapshot: **step0004**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Boolean operations

### Union {#booleans-union}

Join two shapes into one Boolean union intent, not a group of independent objects.


```python
a + b
a | b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new joined shape preserving operand order and nesting.

**Complete examples**

**Stack two boxes**

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Overlapping boxes**

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | unsupported |
| Stub | unsupported |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0004/examples/join/ir.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0004/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0004/api-examples/booleans.union/2.json)

