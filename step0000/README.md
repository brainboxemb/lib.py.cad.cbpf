# Step 0000 — Shared tooling

The repository root owns coding checks, step selection and evidence generation.
Each functional step owns its installable library and its tests. See [testing design](../docs/design/testing.md) and [step0001](../step0001/README.md).

Run from the repository root with Python 3.12:

```sh
python -m venv .venv
# Activate .venv using the platform's usual command.
python -m pip install -e tools
python -m forge_dev_tools --branch dev
```

The runner creates isolated temporary environments for each selected step and
writes results to build/. The default run is full qualification. For local
exploration only, pass --focus and use the optional build.yml contract:

```yaml
schema: 1
branch: issue/3
steps: [step0001]
layers: [unit]
```

Partial runs cannot qualify publication. Permanent branches ignore overrides.
