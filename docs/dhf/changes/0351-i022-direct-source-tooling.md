# Change 0351 — Execute qualification tooling from source

Issue #761, parent #374. Owner-approved direction on 2026-12-09.
Baseline DEV 39417edc. No modeling step.

## Problem and measured evidence

The temporary comparison #762 (run 48290970042, build job 148258221609)
used two fresh host/dev pairs per route on the same hosted runner.
Installed tooling setup: 31.025 and 30.887 seconds. Direct source setup:
15.186 and 15.079 seconds. Mean setup reduction 51.1%; both routes
installed the product in dev, not host, and ran the same 83 representative
tests in every trial. External distribution versions and all top-level
tooling Python file hashes matched. The comparison includes two virtual
environment creations and pip check, unlike the usual host bootstrap.
It is not full product qualification or evidence adoption proof.

## Design impact

Use the existing four qualification module source roots as the explicit
Python import path in the current qualification action. Install only
external dependencies declared in the existing pyproject files; install
CBPF in the development interpreter and in the separate clean interpreter
as before. Keep module ownership and independently installed module checks.
Use a small standard-library helper in common for the declared external
requirements; do not introduce a second dependency manifest, resolver,
cache or workflow. Keep the existing installed route for pinned legacy
layouts and explicit installed-tooling execution.

The existing qualification environment proof must distinguish the source
route from installed tooling. Accept only the exact ordered four source
roots of the clean checkout, never arbitrary PYTHONPATH. Capture the
actual host/dev namespace locations and reject an installed tooling
distribution on the source route. Continue isolated interpreter and
installed-file fingerprinting and exact Git tree/runtime binding.
Use a source-route capture schema version with a fixed, relative tooling
identity; retain the old installed capture version. Reuse/adoption require
an exact match and must fall back to execution on any mismatch. Clean
product examples continue to use an isolated interpreter.

## Ordered work and acceptance

1. Preserve the measured experiment and close it unmerged.
2. Implement declared-dependency setup, controlled source roots and the
   current qualification action/runner route. Preserve the existing
   check names, plan, test counts, legacy behavior and product installs.
3. Add targeted tests for missing local dependencies, incompatible local
   versions, source path identity, and source/installed evidence mismatch.
   Prove the existing installed route and clean product-only route.
4. Run cheap source and independent module checks, then full qualification
   at an integration boundary coordinated with I020/I021 and S134.
   Demonstrate actual source evidence, read-only reuse and permanent
   adoption with the existing trust policy before claiming full acceptance.
5. Update setup documentation. Other workflow/module bootstrap sites and
   the measured full-history checkout in #763 remain separate audit work.

No product/API change, historical snapshot edit, permanent publication
from an exploratory run or relaxation of qualification.
