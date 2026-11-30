# Step0009 — Oriented object references and attachment

See [change 0027](../docs/changes/0027-oriented-object-references.md)
and [design log](design-log.md).

~~~python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)

model = box + cyl.attach(box.right, cyl.bottom)
~~~

The cylinder's local bottom meets the box's right datum. The cylinder
turns to point out of the side. Neither source object is modified.
The + operator performs the Boolean; attach only positions and orients.

Standard references are origin, center, top, bottom, left, right, front
and back. A cylinder's named bottom follows its original axis, while
Anchor.BOTTOM remains the world-bounds placement selector. For a cutter,
attach its center to the selected surface to straddle it, then subtract.

The IR retains both owner snapshots and named references. SolidCraft
currently receives resolved placement/axis, not a persistent native
reference constraint. See the design log for the qualification scope.

Install independently with `python -m pip install ./step0009`.
