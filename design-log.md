# Step0110 — Configurable model import paths

Change 0241 / #556, approved 2026-12-06. Previous accepted snapshot
step0109 2b5ebfead4c659ce0910bb065100ed62378b0457.
The real catalog contains models/components/<name>/cbpf/*.py, with
subassemblies and assemblies following the same layout. Import a flat
file such as HubPanel.py as a normal Python module: import HubPanel;
model = HubPanel.Hub75Panel(...). Explicit search directories and
standard wildcard patterns are configured on the Forge instance.
Use the host-side loading boundary and ordinary Python import resolution.
Keep source compiler/IR/backend unchanged. Scoped search and cache cleanup
isolation for configured flat file module names; no custom import hook,
packages or package manager. Project configuration and Remote host
integration deferred. No native CAD proof needed during focused development;
full primary qualification remains the acceptance gate.

Accepted 2026-12-06: #557 at a77105bfe7f81c0ecb9ad80f1365255fe07bf8d1;
permanent primary 47671542558, extended 47672018921 passed. Snapshot
step0110 d17d63ae42947a008421ad4675164cb48761a9f5 matches accepted tree.
[Completion review](docs/dhf/history/reviews/step0110-import-paths.md).
