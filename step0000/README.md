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
run_strategy: fail-fast
```

Partial runs cannot qualify publication. Permanent branches ignore overrides.

## Failure strategy and maintenance

The default is continue-on-error, which retains evidence from independent
checks after a failure. Use fail-fast to stop at the first failed required
check. Both modes return nonzero for failed or incomplete qualification.

```sh
python -m forge_dev_tools --branch dev --run-strategy fail-fast
python -m forge_dev_tools --branch dev --all-steps
python -m forge_dev_tools --branch issue/3 --focus --run-strategy continue-on-error
```

All-step mode ignores build.yml. Each step runs in isolated environments on
the same CI runner. A failed prerequisite blocks only dependent checks.
Inspect build/<step>/manifest.json, build/<step>/logs/ and
build/regression-summary.json (all-step mode) or build/summary.json.
Manual GitHub Actions all-steps mode is read-only and uploads artifacts.
Ordinary green permanent qualification alone publishes build branches.
