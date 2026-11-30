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
absolute and defaults to that origin. The existing engine, connector and
ordered Boolean operations remain unchanged. No attach or align yet.

Install independently with `python -m pip install ./step0008`.
