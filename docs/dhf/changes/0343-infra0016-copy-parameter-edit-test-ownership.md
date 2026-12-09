# Change 0343 — I016: body copy and parameter edit test ownership

Issue #739, parent #374 (T04/T09). Baseline S132 DEV 9bb23bdba99ffe8b459ea0006028aadfc33be7f1, permanent run 48264754441, evidence 16264202932.

## Scope

Move three existing public Forge integration modules from tests/native_legacy to tests/integration/forge, keeping their names and all four test functions, thirteen collected primary cases and exact assertions. Use shared workspace and query fixtures and the accepted example root. Preserve explicit Forge sessions, logging, saved models, screenshots and trace writing. Add concise Given/When/Then descriptions only. The original cases have no TEST declarations; do not infer new coverage.

| Module | Function | Cases |
| --- | --- | ---: |
| test_body_copy_native.py | test_native_copy_retains_one_source_history_and_independent_geometry | 1 |
| test_body_copy_native.py | test_native_body_name_edges | 7 |
| test_parameter_transforms_native.py | test_edit_parameter_transform | 4 |
| test_parameter_sketch_move_native.py | test_native_moved_hole_parameter | 1 |

Remove only these three legacy entries in qualification.yml. Primary, Extended and retired lists remain unchanged. Update the exact body-copy test path in composition.yml; keep the proof's criteria, operations and other links. No product, functional specification, runtime, workflow or modeling milestone change. S132 removed the active group registry, so there is no group update.

## Acceptance

1. Confirm exact DEV, live PR ownership and actual passing case identities from the S132 permanent artifact. I015 #735 shares only qualification.yml, with three different legacy entries; keep this draft independent while I015 owns the integration boundary.
2. Compare all four test bodies and helper code after reversing fixture arguments, descriptions and equivalent paths. Preserve assertions and named evidence workspaces. Use a branch-local build.yml to request the three destination paths via library_tests, with source checks before SolidCraft. Verify exactly thirteen requested cases execute and 548 are omitted (including all Extended and retired cases), all passed, and that no other primary case executes. Verify the composition proof and diagnostic artifact paths. This is exploratory feedback, not full acceptance.
3. After I015 permanent acceptance, reconcile the shared legacy list against current DEV; remove exactly the additional three entries, keep all I015 changes, and restore the inherited build.yml. Verify the complete physical delta and run full Ready qualification on exact current DEV. Compare all JUnit identities/outcomes after thirteen explicit path mappings, TEST/VER relationships, diagnostic artifacts, selection, and composition with only the declared proof path change. Expected inventory after I015: 1051 functions, 567 to 571 documented, 484 to 480 legacy-pending. Use actual accepted DEV evidence if the baseline changes.
4. Use the existing governed merge; verify permanent current qualification, Extended, agent and website publication and unchanged historical trees. Record exact qualification and iteration evidence. No new gate or reduced acceptance scope.
