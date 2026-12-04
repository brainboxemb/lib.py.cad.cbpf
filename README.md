# Step0016 — Component decorator

~~~python
from forge import Box, component

@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

Plate()
~~~

Calling the factory creates a fresh component; declaring it does not.
See [change 0039](../docs/changes/0039-component-decorator.md).
Install independently with `python -m pip install ./step0016`.
