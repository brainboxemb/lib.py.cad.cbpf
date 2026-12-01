# Step0012 — Extrude

See [change 0031](../docs/changes/0031-extrude.md) and [design log](design-log.md).

~~~python
from forge import Circle2D, Direction, Rectangle2D

profile = Rectangle2D(60, 40) - Circle2D(d=20)
model = profile.extrude(40, dir=Direction.BOTH)
~~~

Explicit named sketches also support extrude. Signed distance, symmetric
total thickness, and independent signed bounds preserve distinct intent.
S12 is a candidate until native geometry, history and reopen checks pass.

Install independently with `python -m pip install ./step0012`.
