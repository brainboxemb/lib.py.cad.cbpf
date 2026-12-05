# CI

Owns conservative software-change classification. The composite action is
only a bootstrap; CAD qualification and Pages remain separate owners.

Install independently with `python -m pip install ./modules/ci` and run
`python -m unittest discover -s modules/ci/tests` from repository root.
The workflow entry point is `python -m forge_dev_ci` (GitHub event/output
variables required). No third-party runtime dependency.
