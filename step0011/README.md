# Step0011 — Sketch

See [change 0030](../docs/changes/0030-first-class-sketch.md) and
[design log](design-log.md).

~~~python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
~~~

One standalone named Sketch owns three authored 2D entities. They
are not solid shapes. The context freezes immutable SketchIR on exit.
No extrusion, implicit Boolean or native topology selection.
Install independently with `python -m pip install ./step0011`.

Independent planar authoring (IR inspection in S11):

~~~python
from forge import Rectangle2D, Circle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
~~~

Native material realization and extrusion are deferred to S12.
