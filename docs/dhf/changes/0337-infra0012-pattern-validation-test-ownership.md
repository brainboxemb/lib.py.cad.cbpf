# Change 0337 — I012: pattern validation test ownership

Issue #726, parent #374 (T09). Baseline DEV 774730316f230ef054c02b2d1fd5a8a999f092e2, accepted I010 software 42867ccc9423ea34e79ca8b856c7d289fe04bb5a; permanent evidence 16258558776. I011 draft evidence 16258940707 confirms the same passing pattern cases. Independent of I011 #724 and S131 #719 at the inspected heads.

## Scope and design impact

Move existing direct pattern authoring validation functions to frontend ownership. Preserve every function name, decorator, parameter value, assertion, diagnostic expectation and body; add Given/When/Then descriptions only where missing or incomplete. Retain mixed SolidCraft command translation and Forge loader functions at their original paths. All cases remain source unit tests. No product, functional specification, runtime, qualification selection, workflow, archive or modeling step change.

| Old module | New module | Function | Cases |
| --- | --- | --- | ---: |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_invalid_count | 5 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_wrong_owner_and_closed_scope | 1 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_dimension_mismatch_rejected | 1 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_incompatible_ratio_rejected | 1 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_invalid_suppression | 4 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_invalid_linear_direction | 3 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_rectangular_requires_two_counts | 1 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_old_public_alignment_is_rejected | 3 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_automatic_pattern_rejects_invalid_initial_count | 5 |
| test_sketch_patterns | frontend/test_sketch_pattern_validation | test_automatic_pattern_rejects_unsupported_context | 4 |
| test_shape_patterns | frontend/test_solid_pattern_validation | test_wrong_feature_owner | 1 |
| test_shape_patterns | frontend/test_solid_pattern_validation | test_empty_feature | 1 |
| test_shape_patterns | frontend/test_solid_pattern_validation | test_old_solid_alignment_is_rejected | 3 |
| test_shape_patterns | frontend/test_solid_pattern_validation | test_pattern_count_one_does_not_relax_other_cardinality_checks | 4 |
| test_direct_pattern_sources | frontend/test_solid_pattern_validation | test_unapplied_unrelated_and_multiply_applied_source_are_rejected | 1 |

All modules are below tests/unit. The exact passing cases occur in actual I011 draft JUnit. The 14 moved TEST declarations refer to 13 VER identities; no other TEST declaration refers to those VER identities. Correct their owner labels in verification/sketch/patterns.yml (9) and verification/features/solid-patterns.yml (4), from unit.legacy to unit.frontend. The methods, independent criteria, IDs and relationships are unchanged. Retain all other verification records and functional specifications exactly. Coordinate these two files with the modeling workstream before integration.

## Ordered acceptance

1. Confirm current DEV, live I011 and S131 path ownership, original passing identities and exclusive VER references. Record this change before implementation.
2. Compare all original function blocks with the moved and retained versions, ignoring only the new or completed descriptions and formatter-required spacing. Check imports and cheap source qualification. Compare the 38 declared node mappings, all existing source outcomes and the exact 13 owner-only verification changes. On the unchanged I010 baseline: 1,050 review functions, 522 to 537 documented, 528 to 513 legacy-pending. If the baseline includes I011, the combined expected delta is 26 functions and 49 cases.
3. Keep the candidate draft until the agreed S131 integration boundary is accepted. Prefer one combined full qualification with the independently witnessed I011 test-only payload if their exact disjoint union is verified, a consolidation change is recorded before integration, and no new overlapping source changes appear. Otherwise qualify individually. Compare to the actual accepted DEV evidence, not fixed historical counts. Preserve all remaining qualification scopes, test outcomes, VER criteria, selection, composition and artifact relationships.
4. Use the existing owner-authorized merge policy. Verify permanent current qualification, Extended, agent and website publication, and untouched historical trees. Record final evidence and actual iteration limits. No mandatory enforcement or new acceptance gate.
