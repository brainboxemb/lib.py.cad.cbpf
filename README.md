# CBPF — CAD-Bridge Python Forge

A lightweight, kernel-less Python library for parametric CAD. Author PythonSCAD-style models with a backend-independent modeling API and execute them through external CAD backends. SolidCraft is the qualified backend; MitCAD is experimental. This project remains independent of production Forge (`scpf`).

Project-owned CBPF source and documentation are available under the [MIT License](LICENSE). External CAD backends and third-party material retain their own license terms.

## Choose a qualified version

The library uses the `cbpf` distribution, import and CLI. The stable
source lane is `main`; development uses `dev`. Each accepted step has
an immutable snapshot tag and matching qualification evidence.
Read the [changelog](CHANGELOG.md) for notable changes by milestone.
Read [main's current step](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/main/ci.yml)
for the stable milestone, and [dev's current step](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/ci.yml)
for development. Do not infer the available features from a different
revision. A published package release is a separate action.

Install the versioned release (Python 3.12 or later) from the
[GitHub releases](https://github.com/brainboxemb/lib.py.cad.cbpf/releases).
The v0.2.3 release uses Stable milestone S0188 and SolidCraft 0.74.0
(Docker runtime v0.3.16).

**Release notice (2026-12-26):** Do not install v0.2.1. It was
published with a functional change under the already accepted S0185
milestone. The maintainer has withdrawn that version from recommended use.
Use v0.2.3. The preceding v0.2.2 release restored the correct milestone
boundary. The historical v0.2.1 tag must not be reused.

```sh
python -m pip install 'git+https://github.com/brainboxemb/lib.py.cad.cbpf.git@v0.2.3'
```

Alternatively, download `cbpf-0.2.3-py3-none-any.whl` from the release,
verify its SHA-256 checksum and install it with:

```sh
python -m pip install ./cbpf-0.2.3-py3-none-any.whl
```

The source distribution is available alongside the wheel. An external
SolidCraft installation is required to generate SolidCraft models; the
Python modeling package itself has no mandatory dependencies.
Historical snapshot tags remain available for projects pinned to earlier
milestones. Do not infer the available features from a different revision.

```python
from cbpf import Box, Anchor

size_mm = 50
body = Box(size_mm, size_mm, size_mm, anchor=Anchor.BOTTOM)
```

[Documentation](https://brainboxemb.github.io/lib.py.cad.cbpf/) · [Development](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/dev) · [Stable qualification](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/build/main)

Library developers start with the [developer workflow](docs/dhf/architecture/development.md), and new developers read the [fundamentals](docs/dhf/architecture/fundamentals.md) first.
Start with the [documentation map](docs/README.md). It distinguishes controlled DHF documentation from working notes. The public API remains canonical at [api/](api/).

The repository contains one active Python package in `src/cbpf`. Tests, examples, API definitions and controlled documentation have separate owners. The root `ci.yml` pins the CAD runtime and qualification selection. Install with `python -m pip install .`. Read the [repository architecture](docs/dhf/architecture/orientation.md) for directory ownership. The current milestone is recorded by `active_step` in `ci.yml`; ordinary PR integrations do not advance it. See the [PR integration lifecycle](docs/dhf/architecture/development.md#pr-integration-lifecycle).

Historical steps are immutable source snapshots on `archive/steps`, tagged `snapshot/stepXXXX`; see the [legacy snapshot index](modules/archive/data/legacy-snapshots.json). Normal qualification uses only the active source. Historical maintenance is a separate operation. Stable promotion to main remains reviewed.

For model authors and agents, use the [model authoring guide](docs/dhf/model-authoring.md) and the qualified API reference for your selected revision.

## Consumer installation and historical maintenance

Pin a qualified commit or `snapshot/step0083` (or later) and install from the
repository root; use `cbpf` for current releases and the original `forge` import for pre-migration snapshots. Pre-S83 commit pins that use
`#subdirectory=stepXXXX` remain valid. Historical snapshot tags themselves
contain the snapshot at their root; Step0000 is tooling documentation only.

Install the qualification packages using the [module instructions](modules/README.md),
then run `python -m forge_dev_tools --branch dev --active-step`. Use the separate
Historical snapshot maintenance workflow for an explicit `verify`,
`qualify` or `publish` request. Qualification creates new diagnostic
artifacts and does not replace accepted evidence; publish renders from
existing evidence. The same maintenance workflow provides `contracts` for the frozen legacy
API corpus, `developer-source` for the source-route diagnostic, and
`developer-native` for the native reproduction diagnostic. These are
explicit operations, not ordinary development qualification. Current API
contracts run during normal CI.

See [test ownership](docs/dhf/architecture/testing.md) and
[maintenance](docs/dhf/changes/0107-maintenance-and-ownership.md).

Development tooling is organized in [independent modules](modules/README.md).
