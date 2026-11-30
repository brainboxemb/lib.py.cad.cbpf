# Step 0001 — Load one box model without a backend

The user owns [model.py](examples/model.py):

```python
from forge import Box

model = Box(60, 40, 10)
```

From the repository root in an isolated Python 3.12 environment:

```sh
python -m pip install ./step0001/cadlib ./step0001/engine
python -m forge_engine step0001/examples/model.py
```

The engine reads and executes the trusted Python file and prints its IR:

```json
{"type": "box", "length": 60.0, "width": 40.0, "height": 10.0}
```

Programmatic usage: `from forge_engine import load_model`, then
`load_model(path)` returns a typed BoxIR. The file must define `model` as a
Box. Missing or unsupported results fail explicitly. This executes arbitrary
Python from the specified trusted file; it is not a security sandbox.

## Architecture

```text
forge_engine CLI
    |
    v
loader.load_model(path) --> executes user model.py
                                 |
                                 v
                         forge frontend (Box)
                                 |
                                 v
                              BoxIR
                                 |
                                 v
                       engine returns typed IR
```

The library remains independently installable; only the engine depends on it.
Box holds one immutable BoxIR, which owns validation. Dimensions are mm along
XYZ, centered in XY and based at Z=0. No geometry is executed, no backend
is installed and no orchestrator is needed yet.

The root runner performs static, unit, integration and documentation gates.
See [step0000](../step0000/README.md). Generated evidence is in
build/step0001/; inspect the actual engine IR, API reference, concepts, JUnit
and coverage. The modeling API extraction is static; concept grouping is owned
by api-concepts.yml. See [change 0002](../docs/changes/0002-step0001-single-box.md).
