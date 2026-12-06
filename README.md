# CBPF — CAD-Bridge Python Forge

A lightweight, kernel-less Python library for parametric CAD. Author PythonSCAD-style models with a backend-independent modeling API and execute them through external CAD backends. CBPF is independent of the production Forge library (scpf).

## Current status

The repository has been renamed from Forge DEV to CBPF. The active package migration is tracked in [#526](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/526). **Main remains the existing stable baseline until reviewed promotion.** The new CBPF import and Drawing support are not yet released here. SolidCraft is the qualified development backend; MitCAD is experimental.

- [Current development README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/README.md)
- [Agent instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/AGENTS.md)
- [Documentation](https://brainboxemb.github.io/lib.py.cad.cbpf/)

For this stable historical baseline, consult [requirements](docs/requirements.md), [architecture](docs/architecture.md), [design impact](docs/design-impact.md) and [model authoring](docs/model-authoring.md). The historical step directories on main retain their original package names and contracts. Active development uses the current root layout on dev, with immutable accepted snapshots in the archive. Stable promotion remains a separate reviewed action.
