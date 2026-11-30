# Step 0001 — Load one box model without a backend

The user owns [model.py](examples/model.py):

```python
from forge import Box

model = Box(60, 40, 10)
```

From the repository root in an isolated Python 3.12 environment:

```sh
python -m pip install ./step0001
python -m forge step0001/examples/model.py
```

Programmatic usage:

```python
from pathlib import Path

from forge.engine import ForgeEngine

engine = ForgeEngine()
ir = engine.load_model(Path("step0001/examples/model.py"))
```

The engine executes trusted Python and returns a typed, immutable BoxIR. The CLI
prints its JSON representation. The script must define model as a Box. Missing
or unsupported results fail explicitly. This is not a security sandbox.

## Architecture

```text
CLI -> ForgeEngine.load_model(path)
              |
              v
         user model.py
              |
              v
       frontend.Box -> ir.BoxIR
              |
              v
        engine returns IR
```

One Python package with explicit frontend, ir and backend directories.
The three domain classes are ForgeEngine (model loading), Box (public modeling
object), and BoxIR (validated immutable value). No duplicate loader class,
factory, Shape base class or orchestrator. Backend is an empty namespace in
this step. Frontend imports IR, never engine or backend. Dimensions are mm
along XYZ, centered in XY and based at Z=0; no geometry is executed.

The root runner performs static, unit, integration and documentation gates.
See [step0000](../step0000/README.md). Generated evidence lives in
build/step0001/. API extraction is static, with concept grouping in
api-concepts.yml. See [change 0002](../docs/changes/0002-step0001-single-box.md).
