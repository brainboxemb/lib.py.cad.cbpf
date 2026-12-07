# Change 0277 — Rotation source-test ownership

Refs #374 (T09). Baseline DEV 7d4ecf50; accepted S116 remains immutable.
Independent of #610, #612 and modeling architecture audit #597. No public
behavior, production source, native runtime or qualification scope change.

## Scope and acceptance

Move five pure body-rotation authoring tests from tests/unit/test_rotate.py
to tests/unit/frontend/test_body_rotation_intent.py. Move two independent
rotation-matrix tests to tests/unit/shared/test_rotation_matrices.py.
Keep the three cross-boundary translator/Forge witnesses on their existing
legacy path, including the fixture path and all mixed assertions. Add module
and function Given/When/Then descriptions only; retain decorators, test
names, inputs, assertions and full original function bodies. No invented
formal TEST/VER links.

1. Inspect source and current PR ownership; preserve every original test
   function exactly apart from inserted docstrings and reviewed path moves.
2. Run focused source checks and compare normalized unit node/outcome
   identities against the baseline. Require seven migrated and three retained
   functions, with no duplicate or lost parameterized cases.
3. Confirm review inventory documented +7 / legacy-pending -7 independently
   of #610. Recheck all full primary outcomes and semantic evidence at the
   compatible next modeling milestone. No standalone merge on frozen S116.
