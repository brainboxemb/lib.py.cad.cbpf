# Step 0002 — Execute one box in SolidCraft

The public model remains unchanged:

```python
from forge import Box

model = Box(60, 40, 10)
```

The default Box origin is its center in all three axes (change 0014).

Install independently: `python -m pip install ./step0002`.
The original `python -m forge step0002/examples/model.py` loads IR
without a CAD runtime.

## Library API

```python
from pathlib import Path

from forge.forge import Forge
from forge.backend.solidcraft import SolidCraftBackend

forge = Forge()
forge.configure_backend(SolidCraftBackend())

with forge:
    ir = forge.load_model(Path("step0002/examples/model.py"))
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
python -m forge step0002/examples/model.py --backend solidcraft
python -m forge step0002/examples/model.py --backend solidcraft --save model.sc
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
[-30,-20,-5] to [30,20,5]. Step0002 translates exactly one BoxIR per
execution. Change 0012 corrects the public script contract in both S1 and S2.

## Session evidence

The real backend test writes session.json (ordered native JSON-RPC requests
and replies), session.md (readable transcript, image data abbreviated),
execution.json (command types, payloads and correlation ID), and the native
stderr log. It preserves collected communication on ordinary test failure.
The library retains the trace in memory; no implicit evidence files are
written by execute. The test verifies request/reply IDs and that only the
explicitly requested operations were sent.
