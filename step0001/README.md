# Step 0001 — Generic model loading without a backend

The user owns [model.py](examples/model.py). Box is centered at the origin
in X, Y and Z (change 0014).

```python
from forge import Box

model = Box(60, 40, 10)
```

From the repository root in an isolated Python 3.12 environment:

```sh
python -m pip install ./step0001
python -m forge step0001/examples/model.py
python -m forge step0001/examples/unsupported_sphere/model.py --error-format json
```

The first command invoking Forge returns a ModelIR containing BoxIR. The
second invocation intentionally fails: Sphere is not available in this step.
The engine executes trusted Python, not sandboxed input.

Programmatic use:

```python
from pathlib import Path

from forge.forge import Forge

ir = Forge().load_model(Path("step0001/examples/model.py"))
```

## Architecture

Forge loads a Shape directly and returns ModelIR. Neither engine nor CLI
knows concrete shape types. Shape converts polymorphically to ShapeIR;
Box and BoxIR own their specific behavior. The IR root delegates
inspection serialization to its children. The frontend and IR do not import
the engine or backend. Structured ForgeError diagnostics are shared by the
engine, CLI and future MCP consumers; source locations are included when known.

The step has one package and no backend dependencies. Geometry is model
intent, not actual CAD geometry. Independent-object qualification is deferred. Change 0012 corrects the
unnecessary public wrapper in this snapshot.

See [step0000](../step0000/README.md) for qualification and
[change 0003](../docs/changes/0003-generic-model-and-diagnostics.md) for the
diagnostic contract and impact. Evidence is under build/step0001/.
