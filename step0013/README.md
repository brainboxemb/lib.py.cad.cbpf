# Step0013 — Independent bodies

See [change 0033](../docs/changes/0033-independent-bodies.md) and [design log](design-log.md).

~~~python
from forge import Box, Cylinder

base = Box(60, 40, 10)
pin = Cylinder(d=10, h=30).move(x=40)
~~~

No required model variable. Existing explicit model scripts remain valid.
Independent bodies are not implicitly joined.

Install independently with `python -m pip install ./step0013`.
