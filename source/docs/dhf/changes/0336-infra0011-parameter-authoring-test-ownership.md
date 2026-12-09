# Change 0336 — I011: parameter authoring test ownership

Issue #723; parent #374 (T09). Baseline DEV 42867ccc9423ea34e79ca8b856c7d289fe04bb5a, I010 full Ready 48249770407, artifact 16258358799. Draft preparation may overlap I010 permanent publication because the source paths are disjoint. Refresh against accepted current DEV before Ready.

## Scope

Move eleven direct frontend functions from the flat unit directory. Each is one existing passing case; no assertion, input, test name or decorator changes. Preserve the existing Given/When/Then description on the shared root binding test. Add descriptions to the other ten and adjust imports only. Keep source compiler, model-loading, SolidCraft command translation and documentation example cases at their original paths. No change to product behavior, specifications, qualification selection, runtime, workflow, archive or modeling step.

| Old module | New module | Function |
| --- | --- | --- |
| test_parameters | frontend/test_parameter_expression | test_expression_preserves_named_dependencies |
| test_parameters | frontend/test_parameter_expression | test_explicit_control_flow_and_units |
| test_parameters | frontend/test_parameter_expression | test_explicit_parameter_not_rewrapped |
| test_parameters | frontend/test_parameter_expression | test_num_returns_plain_numbers_without_mutating_expression |
| test_root_parameter_binding | frontend/test_parameter_expression | test_shared_root_value_binding_preserves_visibility_and_identity |
| test_parameter_units | frontend/test_parameter_geometry_intent | test_radians_use_canonical_degrees_in_rotation |
| test_parameter_geometry | frontend/test_parameter_geometry_intent | test_infer_unit_and_reject_incompatible_unit |
| test_parameter_geometry | frontend/test_parameter_geometry_intent | test_distinct_declarations_cannot_alias |
| test_parameter_transforms | frontend/test_parameter_geometry_intent | test_symbolic_angle_cannot_be_a_length |
| test_parametric_placement | frontend/test_parameter_geometry_intent | test_symbolic_center_retains_correct_initial_extent |
| test_parametric_sketch | frontend/test_parameter_geometry_intent | test_direct_symbolic_rectangle |

All modules are below tests/unit. The neutral edit-cycle test in test_parameter_edits.py belongs to IR rather than frontend and is not included. No model collection, composition or qualification rule refers to the seven source unit modules.

## Acceptance

1. Confirm current source, disjoint paths with I010 and S131, exact original passing identities and import dependencies. Record this change before implementation.
2. Compare the moved functions and retained functions against the original blocks after removing only added descriptions and formatter-required spacing. Verify no unused or missing imports, no duplicate functions, and cheap source qualification.
3. Refresh once against the coordinated accepted DEV boundary; run full Ready, compare all JUnit identities/outcomes after exactly eleven node mappings and all existing TEST/VER, artifact, selection and composition evidence. Expected inventory on I010 baseline: 1,050 functions, 522 to 533 documented, 528 to 517 legacy-pending. If the modeling milestone changes, use its own accepted evidence.
4. Use existing governed merge only after I010 acceptance and coordination with S131. Verify permanent current qualification, Extended, agent and website publication; retain all historical trees. Record exact evidence and iteration limits. No performance claim from moving tests and no new gate.
