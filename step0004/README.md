# Step 0004 — Boolean Join intent

Use the production Forge meaning of + and return the shape directly:

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=5)
model = lower | upper
```

The | operator is equivalent to +. move(x=0, y=0, z=0) records a relative
translation in mm. Boxes in these snapshots start at Z=0, so z=5 places
the upper box on the lower one. Production Forge instead defaults to a
fully centered box; its equivalent offset would be 6.5. That origin
contract is pending separate review. Both operators create BooleanShape
with two operands. The resulting immutable BooleanIR retains the operand
tree and the join operation. No geometry is calculated in the frontend.
The model is one joined intent, not two independent objects. A single Box
is also a valid script result. Forge normalizes a Shape into ModelIR
directly, without a frontend Model wrapper. There is no public Model
class in any corrected snapshot.

```sh
python -m pip install ./step0004
python -m forge step0004/examples/join/model.py
```

Both inherited backends explicitly reject this new intent in S4. The
single-box example and both backends remain available and are regression
tested. S5 will execute translation and join; S6 will add cut and intersection. No
optional edge rounding or function aliases are introduced.

## Retained S3 contracts

This snapshot retains the corrected S3 public shape contract, the stub
and the SolidCraft backend.

Install independently: `python -m pip install ./step0004`.

```python
from pathlib import Path

from forge.backend.stub import StubBackend
from forge.forge import Forge

forge = Forge()
backend = StubBackend()
forge.configure_backend(backend)
with forge:
    ir = forge.load_model(Path("step0004/examples/model.py"))
    result = forge.execute(ir)

print(result)
print(backend.trace)
```

The same `examples/model.py` is used for IR, stub and real CAD execution.

```sh
python -m forge step0004/examples/model.py
python -m forge step0004/examples/model.py --backend stub
python -m forge step0004/examples/model.py --backend solidcraft
```

The first two commands need no CAD runtime. The last requires the pinned
SolidCraft runtime described in runtime.yml and in the S2 documentation.
Configure a backend before opening Forge; close it before replacing it.
Each newly opened stub session resets its trace and identity sequence.
Repeated open/close are harmless. Each successful execution accepts exactly
one BoxIR and returns a simulated body name and execution ID. These IDs are
session-local, not CAD handles. The trace is an independent copy and remains
available after close. Unsupported model intent, measurement, native save and
screenshot produce structured diagnostics. No geometry, files or images are
implicitly created. The CLI's --workspace option applies only to SolidCraft.

Qualification records simulated execution in
examples/stub_single_box/execution.json and actual SolidCraft execution,
geometry verification, native session and preview in examples/single_box/.
The stub does not claim observed CAD geometry. Change 0012 also corrects the public script contract in S1–S3.

## Real CAD execution (retained from S2)

```python
from pathlib import Path

from forge.forge import Forge
from forge.backend.solidcraft import SolidCraftBackend

forge = Forge()
forge.configure_backend(SolidCraftBackend())

with forge:
    ir = forge.load_model(Path("step0004/examples/model.py"))
    result = forge.execute(ir)
    bodies = forge.measure()
    forge.save("model.sc")
    forge.screenshot("preview.png", view="iso", width=800, height=600)
```

Only execute is needed to create geometry. Measurement, save and screenshot
are independent optional operations on the same live design. Context exit
releases the native session; explicit open/close is also supported.
Backend selection is explicit and does not start a session. Close an active
session before replacing its backend. Forge() remains backend-free.
The backend workspace defaults to the current directory and limits native
file access. It does not create an output directory or write test artifacts.

The CLI is an optional consumer of these methods. With solidcraft-cli on PATH:

```sh
python -m forge step0004/examples/model.py --backend solidcraft
python -m forge step0004/examples/model.py --backend solidcraft --save model.sc
```

## Responsibilities

Forge owns backend selection, lifecycle and screenshot options.
SolidCraftTranslator maps ModelIR to typed Command objects.
Box -> BoxIR -> BoxCommand is the first geometry chain.
SolidCraftBackend implements native operations; SolidCraftSession owns
persistent JSON-RPC transport. Neither creates verification artifacts.
Tests are library clients that explicitly request measurement, save and
preview, independently verify geometry and persist evidence.

CI uses the runtime in runtime.yml and verifies its CLI version, recording
the image digest. Expected geometry: one closed solid, 24000 mm³, bounds
[-30,-20,0] to [30,20,10]. The SolidCraft backend translates exactly one BoxIR per
execution. The native backend is unchanged by change 0012.

## Session evidence

The real backend test writes session.json (ordered native JSON-RPC requests
and replies), session.md (readable transcript, image data abbreviated),
execution.json (command types, payloads and correlation ID), and the native
stderr log. It preserves collected communication on ordinary test failure.
The library retains the trace in memory; no implicit evidence files are
written by execute. The test verifies request/reply IDs and that only the
explicitly requested operations were sent.
