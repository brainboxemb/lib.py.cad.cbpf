# Step0008 — Primitive origins and absolute placement

See [change 0026](../docs/changes/0026-primitive-origin-and-placement.md)
and [design log](design-log.md).

~~~python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
~~~

~~~python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
~~~

The selected bounds datum is the local origin. Move is relative; at is
absolute and defaults to that origin. Primitive move changes initial placement;
moving a composite authors a native body Move after its Boolean history.
A Boolean inherits its authored left operand's origin; composite at positions
that origin using a native Move. Explicit composite anchors are deferred. The engine and connector remain unchanged.
No attach or align yet.

~~~python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 10).move(z=10)
model = (a + b).move(x=20)
~~~

SolidCraft executes NEW, JOIN, MOVE. The MOVE targets the observed JOIN result.

Install independently with `python -m pip install ./step0008`.
