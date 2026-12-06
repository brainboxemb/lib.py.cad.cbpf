---
title: "Cheatsheet"
---

# Modeling cheatsheet

Snapshot: **step0002**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/#primitives-box) | `Box(length, width, height)` | Create a rectangular solid centered on the origin in X, Y and Z. |

## Examples

**Simple box**

```python
from forge import Box

model = Box(12, 8, 4)
```

