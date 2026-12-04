# Step0037 — Solid chamfer (candidate)

Adds native chamfer to the shared edge selection contract from S36.

```python
from forge import Box, Edges, FRONT, LEFT

plate = Box(80, 50, 15)
model = plate.chamfer(1, edges=Edges.VERTICAL)
model = plate.chamfer(2, distance2=4, edges=FRONT + LEFT)
```

Equal and asymmetric setbacks retain native scalar expressions. Select
actual owner-relative geometry through the existing backend resolver.
No additional topology layer; no automatic tangent chaining.
Flip intent remains representable, but flip=True is rejected by this
SolidCraft 0.50.0 backend until native orientation is qualified (#184).
See design-log.md for qualification and limitations.
