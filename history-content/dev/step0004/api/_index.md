---
title: "API Reference"
---

## Categories

- [Shape](shape/)
- [Primitives](primitives/)
- [Transformations](transformations/)
- [Boolean operations](booleans/)

# Modeling API

Snapshot: **step0004**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid centered on the origin in X, Y and Z.


```python
Box(length, width, height)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Dimension along X. Finite and positive. |
| width | float | mm | Required | Dimension along Y. Finite and positive. |
| height | float | mm | Required | Dimension along Z. Finite and positive. |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Complete examples**

**Simple box**

```python
from forge import Box

model = Box(12, 8, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/api-examples/primitives.box/1.json)

## Transformations

### move {#transformations-move}

Translate a shape by relative XYZ offsets without modifying the original.


```python
shape.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | Relative X displacement. Finite. |
| y | float | mm | 0 | Relative Y displacement. Finite. |
| z | float | mm | 0 | Relative Z displacement. Finite. |

**Returns:** Shape. A translated shape preserving the original geometry intent.

**Complete examples**

**Move a box**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | unsupported |
| Stub | unsupported |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/join/ir.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/api-examples/transformations.move/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/examples/join/ir.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0004/api-examples/booleans.union/2.json)

