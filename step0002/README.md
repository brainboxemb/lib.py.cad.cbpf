# Step 0002 — Execute one box in SolidCraft

The public model remains unchanged:

```python
from forge import Box, Model

model = Model(Box(60, 40, 10))
```

Install this snapshot independently: `python -m pip install ./step0002`.
The original `python -m forge step0002/examples/model.py` still loads IR
without a CAD runtime.

With a compatible native solidcraft-cli on PATH:

```sh
python -m forge step0002/examples/model.py --backend solidcraft --output build/manual
```

Programmatic API:

```python
from pathlib import Path

from forge.forge import Forge
from forge.backend.solidcraft import SolidCraftBackend

forge = Forge()
ir = forge.load_model(Path("step0002/examples/model.py"))
result = forge.execute(ir, SolidCraftBackend(), Path("build/manual"))
```

Forge owns the application entry point. Backend defines the execution contract.
SolidCraftTranslator maps ModelIR to native Command objects without a runtime.
For a box the chain is Box -> BoxIR -> BoxCommand. BoxCommand owns native
parameters and serialization; the translator owns the IR-to-command mapping.
SolidCraftBackend executes Command objects polymorphically and interprets
returned geometry without knowing concrete command classes.
SolidCraftSession owns the native process and JSON-RPC communication.
The backend uses one persistent headless SolidCraft session for create,
measure, save and screenshot. No AI or external MCP service is needed.

CI uses the immutable runtime in runtime.yml, verifies its CLI version and
records the pulled image digest. Backend-only setup does not affect frontend
qualification. See change 0006. Expected geometry: one closed solid,
24000 mm³, bounds [-30,-20,0] to [30,20,10]. Backend tests compare actual
measurements to these independent expectations.

All modeling, translation and execution behavior belongs to the importable
forge Python package. The model.py example and the optional CLI are consumers,
not alternative implementations. Library methods never require running a
separate Python script to translate or execute geometry.

The current scope is exactly one supported BoxIR; other backend operations
are rejected explicitly. No change to step0001.
