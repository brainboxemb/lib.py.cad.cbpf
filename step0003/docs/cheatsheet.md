# Modeling cheatsheet

Snapshot: **step0003**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](modeling.md#primitives-box) | `Box(length, width, height)` | Create a rectangular solid centered on the origin in X, Y and Z. |

## Examples

**Simple box**

```python
from forge import Box

model = Box(12, 8, 4)
```
