---
title: "Cheatsheet"
---

# Modeling cheatsheet

Snapshot: **step0004**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/#primitives-box) | `Box(length, width, height)` | Create a rectangular solid centered on the origin in X, Y and Z. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [move](../api/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Translate a shape by relative XYZ offsets without modifying the original. |

## Boolean operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [Union](../api/#booleans-union) | `a + b / a \| b` | Join two shapes into one Boolean union intent, not a group of independent objects. |

## Examples

**Simple box**

```python
from forge import Box

model = Box(12, 8, 4)
```

**Move a box**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**Stack two boxes**

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

