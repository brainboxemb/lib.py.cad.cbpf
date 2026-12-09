# CI

Owns software-change classification, independent module selection and test
execution, and downstream workflow dispatch. Product qualification,
publication and archive behavior remain with their respective owners.

## Qualification workflow

[`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) contains only
the executable workflow wiring: triggers, inputs, permissions, dependencies,
conditions, named steps, commands and artifact declarations. Implementation
belongs to the owning Python module. Concise YAML comments explain
non-obvious constraints and dependencies; this README describes the
broader lifecycle and usage.

| Entry point | Behavior |
| --- | --- |
| Draft PR | Fast feedback or the explicitly selected build.yml scope. |
| Ready PR | Complete active-step acceptance; exact prior evidence may be reused. |
| MAIN/DEV push or qualification dispatch | Qualify and publish durable evidence. |
| Focused dispatch or temporary branch | Read-only qualification. |
| Module dispatch | Independently installed module tests without CAD. |
| DEV archive dispatch | Recover an accepted snapshot using exact source and evidence SHAs. |

The required PR job is `qualify-read-only`; supplementary module checks
select affected owners and reverse dependencies from the exact PR diff.
Only permanent-lane publication jobs receive write permissions.
The candidate checkout never publishes evidence.

Permanent qualification publishes evidence before requesting independent
Extended, Pages or history work. Archive acceptance requires a newly
accepted milestone, or an explicit recovery request. DEV agent publication
follows qualification and any required archive. The DEV Pages request waits
for agent publication to settle before pinning build/dev; an agent failure
must not prevent the existing independent Pages delivery.

See the [development lifecycle](../../docs/dhf/architecture/development.md#pr-integration-lifecycle)
for the full acceptance contract and the
[merge policy](../../docs/dhf/architecture/development-policy.md)
for authorization.

## Commands and tests

The change classifier runs with `python -m forge_dev_ci` and the module
selector with `python -m forge_dev_ci.module_selection` (GitHub event/output
variables required). The classifier uses the standard library; module
selection uses PyYAML to read ownership metadata.

The workflow entry point `src/forge_dev_ci/workflow.py` provides
`pages`, `history`, `extended` and `module-test` commands. It uses
the standard library and runs directly from source.

Install independently with `python -m pip install ./modules/ci` and run
`python -m unittest discover -s modules/ci/tests` from repository root.
