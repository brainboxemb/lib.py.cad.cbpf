# Step0010 — On and Align

See [change 0029](../docs/changes/0029-on-and-align.md) and
[design log](design-log.md).

~~~python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
~~~

On mates the local bottom and applies XY offsets in the target datum frame.
Align translates along the common plane normal without rotation.

~~~python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
~~~

The second example realizes only the aligned child. The target is an
immutable construction reference, not an implicit body. Both methods
remain independent of Boolean operations and actual native face queries.

Install independently with `python -m pip install ./step0010`.
