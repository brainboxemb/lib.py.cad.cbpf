# Step0015 — Component context

Author independent solid bodies in a named component:

~~~python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
~~~

See [change 0037](../docs/changes/0037-component-context.md) and [design log](design-log.md).
The first occurrence is at identity placement; reuse, placement, grounding and nesting are deferred.
Install independently with `python -m pip install ./step0015`.
