# Change 0341 — I015: presentation, loft and revolve integration test ownership

Issue #733; parent #374 (T04/T09). Baseline DEV 60572962901f700b1a7559ec618496e09c523464, combined I011–I013 full Ready 48259351690, artifact 16261768121, permanent qualification 48260295882 pending at preparation. S131 permanent artifact 16261229274 has identical primary SolidCraft cases and outcomes.

## Scope and design impact

Move the three complete public Forge integration modules from tests/native_legacy to tests/integration/forge, with unchanged basenames, function names and parameter values. Replace the cross-test _runtime and _query imports with existing native_case and native_query fixtures. Use snapshot_examples for the documented models instead of directory-depth calculations. Preserve explicit independent Forge sessions, saved-edit sequences, model and evidence filenames, commands, measurements, assertions, local helpers and trace writes. Add Given/When/Then descriptions. Do not opt in to persistent session roles, add evidence links, reduce execution or change the model inputs.

| Module | Function | Existing cases |
| --- | --- | ---: |
| test_presentation_native.py | test_public_final_body_presentation | 2 |
| test_presentation_native.py | test_public_copy_material_reuse_and_saved_edit | 1 |
| test_presentation_native.py | test_public_conflicting_materials_fail_before_geometry | 1 |
| test_presentation_native.py | test_public_presentation_documented_example | 1 |
| test_presentation_native.py | test_public_linked_component_presentation | 1 |
| test_loft_native.py | test_loft_documented_example | 1 |
| test_loft_native.py | test_loft_saved_height_and_radius | 1 |
| test_revolve_native.py | test_revolve_documented_example | 1 |
| test_revolve_native.py | test_shifted_revolve_saved_angle | 2 |

The nine existing TEST declarations link exclusively to nine VER identities. Correct their owner labels from native.legacy to integration.forge in verification/features/presentation.yml (5), loft.yml (2), revolve.yml (2), without changing criteria, methods or links. Remove only the three corresponding entries in qualification.yml legacy; keep primary/Extended/retired and model-collections.yml unchanged. No composition proof references these modules. No production, functional specification, runtime, workflow, archive or modeling step change.

## Ordered acceptance

1. Confirm current DEV and disjoint paths with I014 #732 and any live modeling PR. Document before implementation. Compare original and migrated ASTs, normalizing only fixture arguments, helper call injection, descriptions and equivalent snapshot paths; preserve original assertion expressions.
2. Run cheap source and contract qualification first, with unchanged inherited build.yml. Verify all 1051 review functions retained; on the I011–I013 baseline expect 558 to 567 documented, 493 to 484 legacy-pending and primary CAD legacy 113 to 104. Actual CAD collection and lifecycle still require execution.
3. Refresh against accepted current DEV after coordinated I014 integration boundary. Full Ready must retain all eight JUnit report identities/outcomes after exactly eleven primary CAD node mappings, all existing TEST/VER relationships, selection scope and model artifact/trace paths. Compare all qualification selection identities after mapping the three file paths; preserve composition and API/modeling output. Generated specification records differ only in nine owner fields. Retain all nine existing trace links and five previously unlinked presentation cases without implying new evidence. If baseline changes, compare to its own accepted evidence.
4. Existing governed merge; verify permanent current qualification, Extended, agent and website publication and unchanged historical trees. Record exact evidence and actual performance; no speedup claimed from relocating tests.
