---
title: "Boolean operations"
---


# Modeling API

Snapshot: **step0005**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Boolean operations

### Union {#booleans-union}

Use + or &#124; between two Shapes to form a Boolean union. Both operators have the same meaning. The result is a new composite Shape; neither original operand is changed.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

In S5, SolidCraft supports connected primitive unions that join successfully in traversal order. This is not a group of independent objects or an assembly.


```python
a + b
a | b
```

**Usage**

Combine two overlapping boxes.

```python
from forge import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Stack two boxes using a relative placement.

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower + upper
```

Chain three shapes.

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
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

**Chain three boxes**

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0005/api-examples/booleans.union/3.json)

