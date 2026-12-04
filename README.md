# Step0039 — Embedded Connector Support (candidate)

```python
from forge.forge import Forge
from forge.backend.solidcraft import EmbeddedConnector, SolidCraftBackend

forge = Forge()
forge.configure_backend(SolidCraftBackend(connector=EmbeddedConnector(host_run)))
ir = forge.load_model(source, filename="model.py")
with forge:
    result = forge.execute(ir)
```

The host callback accepts the native command name and JSON arguments and
returns native JSON. The same backend translates and binds actual native
identities; no separate geometry engine, subprocess or MCP handshake in
embedded mode. Host owns document persistence, permissions and rollback.
Embedded execution IDs are local to the backend instance. Native host
qualification is required; see design-log.md.
