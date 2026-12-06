---
title: "Cheatsheet"
---

# Modeling cheatsheet

Snapshot: **step0005**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/#primitives-box) | `Box(length, width, height)` | Create a centered rectangular solid. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [move](../api/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |

## Boolean operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [Union](../api/#booleans-union) | `a + b / a \| b` | Combine shapes into a single geometry. |

## Examples

**Box**

```python
from forge import Box

model = Box(60, 40, 10)
```

**move**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**Union**

```python
from forge import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

