# Change 0335 — I010: component authoring test ownership

Issue #721, parent #374 (T09). Baseline DEV 2a86eec318410db8e2f4072067b81d5242dcb003; accepted I009 software revision 1b68e6b1549283228ef319231bfb7422da1f8a38, permanent qualification 48246677522, artifact 16256738625.

## Scope and design impact

Move the following existing direct frontend tests into owned frontend modules. Retain all test names, decorators, parameter values, function bodies and assertions; add Given/When/Then descriptions and adjust only imports. The six presentation TEST/VER markers remain unchanged. The other functions in the old files exercise the Forge loader or SolidCraft command translation and remain at their original paths. No test selection, product, specification, runtime, workflow, archive or modeling step change.

| Old module | New module | Function | Collected cases |
| --- | --- | --- | ---: |
| test_component | frontend/test_component_authoring | test_component_direct_context | 1 |
| test_component_decorator | frontend/test_component_authoring | test_constructor_and_single_shape | 1 |
| test_component_decorator | frontend/test_component_authoring | test_invalid_class | 1 |
| test_component_enum | frontend/test_enum_binding | test_numeric_enum_is_never_an_automatic_parameter | 2 |
| test_component_presentation | frontend/test_component_presentation_intent | test_context_and_fluent_defaults_match | 1 |
| test_component_presentation | frontend/test_component_presentation_intent | test_existing_factory_fields_not_intercepted | 1 |
| test_component_presentation | frontend/test_component_presentation_intent | test_assignment_after_exposure_rejected | 5 |
| test_component_presentation | frontend/test_component_presentation_intent | test_frozen_child_and_linked_definition_identity | 1 |
| test_component_presentation | frontend/test_component_presentation_intent | test_invalid_component_defaults_rejected | 1 |
| test_component_presentation | frontend/test_component_presentation_intent | test_configuration_seals_component_defaults | 1 |

All modules are below tests/unit. The exact 15 case identities occur in the accepted I009 JUnit artifact. No composition or qualification mapping points to these source unit modules.

## Ordered acceptance

1. Confirm live DEV and S131 #719 path ownership, review imports and function dependencies. Record this change before implementation.
2. Compare the ten original functions with the moved versions after removing only added docstrings; compare retained function bodies and decorators exactly. Check imports, format and cheap draft qualification.
3. Full Ready qualification on current DEV, preserving all JUnit identities and outcomes after the 15 declared path mappings, TEST/VER relationships, observed artifact paths, selection and composition evidence. Expected review inventory on the same baseline: 1,050 functions, 512 to 522 documented, 538 to 528 legacy-pending. If DEV changes, compare to its own accepted evidence rather than treating S130 counts as fixed.
4. Coordinate the integration boundary with S131, use the existing governed merge, verify permanent qualification, Extended, agent and website publication, and untouched historical trees. Record exact results and actual iteration limits in a final review. No performance claim from moving tests. No mandatory enforcement or new classification.
