# Step0014 — Diagnostics and logging

See [change 0034](../docs/changes/0034-diagnostics-logging.md) and [design log](design-log.md).

The modeling API and kernel responsibilities are unchanged. Opt in before
loading a model:

~~~python
from pathlib import Path
from forge.forge import Forge

forge = Forge()
forge.configure_logging("build/logs", level="INFO")
with forge:
    ir = forge.load_model(Path("examples/model.py"))
    # Configure the backend before entering the context if executing.
print(forge.session_directory)
~~~

CLI: `python -m forge examples/model.py --log-dir build/logs --log-level INFO`.

Each logging session receives a local timestamp directory, with -01, -02
only on collision. The readable forge.log and diagnostics.json are
separate from native solidcraft/session.json and stderr.log. Close Forge
(or use its context manager) to finish the session. No automatic geometry
output, no new geometry checks, and no suppressed native failures.

Install independently with `python -m pip install ./step0014`.
