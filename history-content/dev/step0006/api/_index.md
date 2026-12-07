---
title: "API Reference"
---

## Categories

- [Shape](shape/)
- [Primitives](primitives/)
- [Transformations](transformations/)
- [Boolean operations](booleans/)

# Modeling API

Snapshot: **step0006**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The origin is at the center in all three axes. Dimensions must be finite and strictly positive.


```python
Box(length, width, height)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from forge import Box

model = Box(60, 40, 10)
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

model = Box(60, 40, 10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/primitives.box/1.json)

## Transformations

### move {#transformations-move}

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. Repeated moves add their offsets.

The original shape is unchanged. Moving a composite moves all its geometry together. This operation describes placement, not a separate native move feature.


```python
shape.move(x=0, y=0, z=0)
```

**Usage**

Move a box 6.5 mm upwards along Z.

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

Move in all three axes, including a negative Y offset.

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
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

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/move/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/move/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/move/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/stub_move/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/transformations.move/1.json)

## Boolean operations

### Cut {#booleans-cut}

Subtract the right shape from the left shape. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


```python
a - b
```

**Usage**

Cut a rectangular through-hole.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

Cut a previously joined shape.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Complete examples**

**cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**moved cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

**nested cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

**unchanged cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.cut/4.json)

### Intersect {#booleans-intersect}

Keep only the geometry shared by both shapes. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


```python
a & b
```

**Usage**

Keep the overlap of two boxes.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

Intersect with a composite tool.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Complete examples**

**intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**composite intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

**containing intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.intersect/3.json)

### Union {#booleans-union}

Use + or &#124; between two Shapes to form a Boolean union. Both operators have the same meaning. The result is a new composite Shape; neither original operand is changed.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

Composite operands retain their Boolean relationships.

Current implementation limitation: the S6 Forge SolidCraft backend supports connected unions with one surviving native body. Review of empty and multi-body results is tracked in design issue #44. This is not a group of independent objects or an assembly.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0006/api-examples/booleans.union/3.json)

