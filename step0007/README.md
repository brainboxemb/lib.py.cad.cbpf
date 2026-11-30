# Step0007 — Heterogeneous primitive geometry

Adds centered Cylinder and Sphere with principal and arbitrary axis directions.
See [approved change 0023](../docs/changes/0023-heterogeneous-primitives.md)
and [design log](design-log.md).

~~~python
from forge import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
~~~

~~~python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
~~~

Install independently with `python -m pip install ./step0007`.
The engine, session and connector remain unchanged from S6.
