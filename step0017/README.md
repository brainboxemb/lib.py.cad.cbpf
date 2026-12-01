# Step0017 — Linked component copy

~~~python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
~~~

One definition, three occurrences. Copy inherits the source occurrence's
pose; no independent geometry is created. All poses are identity in S17.
See [change 0040](../docs/changes/0040-linked-component-copy.md).
Rotation and translation follow in S18; mirror is a separate review.
