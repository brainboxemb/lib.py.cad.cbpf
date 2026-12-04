# Test migration review inventory

Baseline: accepted S80, source `41067d614f1441dcbfc69c7cebe2a10b5e70c33f`, permanent qualification
47298842905, published primary JUnit and composition manifest. This is a
review aid, not new acceptance evidence. The S80 snapshot remains unchanged (392 primary native nodes, 1043 unit nodes).
Step0081 adopts the reviewed tests from #356; all other assertions remain
executable in primary or extended. The following tables describe the initial
migration checkpoint, followed by the S81 ownership and scope changes.

## Reviewed migration slices

| Original module | Original cases | Candidate owner / cases | Status |
| --- | ---: | --- | --- |
| test_shell_native.py | 5 | Direct adapter 4; public Forge 1 | Green 47299402451 and 47300261301 |
| test_tube_family_native.py | 8 | Public Forge 8 | Green 47299402451 and 47300261301 |
| test_translation.py (unit) | 7 | Backend 7 | Green 47300261301 |
| test_commands.py (unit) | 1 | Backend 1 | Green 47300261301 |
| test_shell.py (unit) | 8 | Frontend 8; backend binding 1 | Green 47300261301 |
| test_tube_family.py (unit) | 10 | Frontend 10 | Green 47300261301 |
| test_session_notifications.py (unit) | 9 | Backend 9 | Green 47300261301 |
| test_backend.py (unit) | 13 | Engine 2; remaining adapter cases pending | Partial |

Native Shell coverage: rectangular and round saved edits, ellipse offset ray
and through-opening, persisted wall/diameter/height, impossible thickness,
public shell_box IR/volume/native file/preview. Tube coverage: three documented
examples, X/Y/Z noncentral round anchors, rect/oval anchor and saved edits.
Public documentation artifacts retain their original case directory names.
No primary-to-extended reassignment has been implemented for these original
13 cases. The new primary pilot adds one independent Box adapter case. The
separate extended saved-edit pilot is an additional illustrative case.

Source-unit candidate: 38 passed in 0.30 s, one source integration passed.
The unit report counts parameterized pytest cases, not docstring functions.
The original mixed backend module is only partly migrated; its other tests
remain pending. New engine tests use the abstract Backend mock, not a native
adapter. The old combined Shell intent+translation test becomes two owner
tests without discarding its assertions.

## Native review queue

Times are summed JUnit case times on the identified permanent run; they are
not wall-clock savings with three workers. Existing primary/extended/retired
scope is unchanged. Composition IDs are explicit proof references only;
absence does not mean a test is redundant or unlinked to documentation.
Pending means its ownership and unique assertions still require review.

| Original module | Existing scope | Primary cases | Sum seconds | Composition proof IDs | Migration |
| --- | --- | ---: | ---: | --- | --- |
| [test_tube_family_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_tube_family_native.py) | primary | 8 | 58.05 | — | candidate qualified |
| [test_shell_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_shell_native.py) | primary | 5 | 37.45 | — | candidate qualified |
| [test_hole_composition_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_hole_composition_native.py) | primary | 2 | 27.08 | — | pending |
| [test_solidcraft.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_solidcraft.py) | primary | 49 | 20.55 | — | pending |
| [test_sketch_patterns_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_sketch_patterns_native.py) | primary | 7 | 17.77 | — | pending |
| [test_named_contour_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_named_contour_native.py) | primary | 15 | 16.34 | named-edge-after-cut, named-edge-removed, named-edge-edit | pending |
| [test_hub75_seam_loft_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_hub75_seam_loft_native.py) | primary | 1 | 12.49 | — | pending |
| [test_signed_extrusion_hole_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_signed_extrusion_hole_native.py) | primary | 3 | 12.22 | — | pending |
| [test_profile_selection_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_profile_selection_native.py) | primary | 5 | 9.62 | — | pending |
| [test_edge_groups_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_edge_groups_native.py) | primary | 21 | 8.50 | — | pending |
| [test_composite_reference_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_composite_reference_native.py) | primary | 4 | 7.75 | composite-top-associative-join | pending |
| [test_curved_slots_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_curved_slots_native.py) | primary | 10 | 6.97 | — | pending |
| [test_basic_3d_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_basic_3d_native.py) | primary | 20 | 6.62 | — | pending |
| [test_straight_slots_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_straight_slots_native.py) | primary | 12 | 6.07 | — | pending |
| [test_standard_plane_frames_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_standard_plane_frames_native.py) | primary | 18 | 5.83 | — | pending |
| [test_hole_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_hole_native.py) | primary | 11 | 5.09 | — | pending |
| [test_mounting_rail_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_mounting_rail_native.py) | primary | 1 | 4.95 | rail-mixed-patterns | pending |
| [test_modeled_thread_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_modeled_thread_native.py) | primary | 1 | 4.77 | — | pending |
| [test_closed_hub75_guide_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_closed_hub75_guide_native.py) | primary | 4 | 4.73 | — | pending |
| [test_basic_2d_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_basic_2d_native.py) | primary | 11 | 4.61 | — | pending |
| [test_extrude_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_extrude_native.py) | primary | 9 | 4.57 | — | pending |
| [test_face_extrusion_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_face_extrusion_native.py) | primary | 7 | 4.38 | attached-extrusion-upstream | pending |
| [test_chamfer_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_chamfer_native.py) | primary | 9 | 4.29 | — | pending |
| [test_parameter_publication_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parameter_publication_native.py) | primary | 1 | 4.24 | — | pending |
| [test_round_dimensions_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_round_dimensions_native.py) | primary | 5 | 4.13 | — | pending |
| [test_symbolic_diagonal_slots_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_symbolic_diagonal_slots_native.py) | primary | 5 | 4.03 | — | pending |
| [test_parametric_sketch_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parametric_sketch_native.py) | primary | 6 | 3.99 | — | pending |
| [test_component_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_component_native.py) | primary | 8 | 3.97 | — | pending |
| [test_corner_bracket_face_provenance_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_corner_bracket_face_provenance_native.py) | primary | 3 | 3.76 | — | pending |
| [test_tangent_chain_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_tangent_chain_native.py) | primary | 2 | 3.57 | — | pending |
| [test_hub75_revolve_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_hub75_revolve_native.py) | primary | 2 | 3.47 | — | pending |
| [test_edge_composition_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_edge_composition_native.py) | primary | 4 | 3.29 | — | pending |
| [test_shape_patterns_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_shape_patterns_native.py) | primary | 5 | 3.27 | feature-pattern-edit | pending |
| [test_contour_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_contour_native.py) | primary | 6 | 3.22 | — | pending |
| [test_cardinal_datum_through_all_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_cardinal_datum_through_all_native.py) | primary | 5 | 3.10 | — | pending |
| [test_modeled_thread_migration_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_modeled_thread_migration_native.py) | primary | 1 | 3.04 | — | pending |
| [test_parametric_placement_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parametric_placement_native.py) | primary | 9 | 3.01 | — | pending |
| [test_text2d_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_text2d_native.py) | primary | 3 | 2.79 | — | pending |
| [test_body_copy_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_body_copy_native.py) | primary | 8 | 2.79 | linked-copy | pending |
| [test_fillet_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_fillet_native.py) | primary | 3 | 2.64 | — | pending |
| [test_direct_vent_pattern_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_direct_vent_pattern_native.py) | primary | 1 | 2.58 | vent-direct-cut-pattern | pending |
| [test_consumer_plate_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_consumer_plate_native.py) | primary | 1 | 2.32 | plate-fillet-hole-pattern | pending |
| [test_component_enum_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_component_enum_native.py) | primary | 3 | 2.23 | — | pending |
| [test_presentation_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_presentation_native.py) | primary | 6 | 2.16 | — | pending |
| [test_revolve_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_revolve_native.py) | primary | 3 | 2.13 | — | pending |
| [test_parameters_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parameters_native.py) | primary | 3 | 1.94 | — | pending |
| [test_rounded_contour_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_rounded_contour_native.py) | primary | 3 | 1.87 | — | pending |
| [test_faces_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_faces_native.py) | primary | 5 | 1.79 | actual-face-after-cut, actual-face-after-rotate, missing-sphere-plane, ambiguous-stepped-plane | pending |
| [test_hole_inferred_direction_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_hole_inferred_direction_native.py) | primary | 8 | 1.66 | absolute-hole-symbolic, absolute-hole-edge-reject, absolute-hole-corner-reject | pending |
| [test_embedded_plate_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_embedded_plate_native.py) | primary | 1 | 1.66 | embedded-plate | pending |
| [test_path_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_path_native.py) | primary | 3 | 1.63 | — | pending |
| [test_consumer_bracket_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_consumer_bracket_native.py) | primary | 1 | 1.62 | bracket-adjacent-edge-hole | pending |
| [test_native_placement_probe.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_native_placement_probe.py) | primary | 2 | 1.58 | same-owner-box-on | pending |
| [test_independent_bodies.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_independent_bodies.py) | primary | 4 | 1.55 | split-cut, empty-intersection | pending |
| [test_named_operations_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_named_operations_native.py) | primary | 2 | 1.50 | — | pending |
| [test_direct_hole_pattern_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_direct_hole_pattern_native.py) | primary | 3 | 1.45 | direct-hole-linear, direct-hole-circular, direct-hole-path | pending |
| [test_component_parameter_scope.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_component_parameter_scope.py) | primary | 3 | 1.45 | — | pending |
| [test_named_contour_probe_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_named_contour_probe_native.py) | primary | 2 | 1.23 | — | pending |
| [test_parameter_transforms_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parameter_transforms_native.py) | primary | 4 | 1.17 | — | pending |
| [test_loft_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_loft_native.py) | primary | 2 | 1.13 | — | pending |
| [test_solidcraft_plate_composition_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_solidcraft_plate_composition_native.py) | primary | 1 | 1.11 | solidcraft-parametric-fillet-hole-plate | pending |
| [test_slot_family_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_slot_family_native.py) | primary | 1 | 1.07 | — | pending |
| [test_pattern_alignment_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_pattern_alignment_native.py) | primary | 4 | 0.90 | — | pending |
| [test_dimensioned_constants_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_dimensioned_constants_native.py) | primary | 3 | 0.85 | — | pending |
| [test_parameter_units_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parameter_units_native.py) | primary | 5 | 0.77 | — | pending |
| [test_cadmath_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_cadmath_native.py) | primary | 2 | 0.73 | — | pending |
| [test_runtime_migration.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_runtime_migration.py) | primary | 1 | 0.60 | — | pending |
| [test_parameter_sketch_move_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parameter_sketch_move_native.py) | primary | 1 | 0.55 | — | pending |
| [test_contour_transformations_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_contour_transformations_native.py) | primary | 1 | 0.36 | — | pending |
| [test_sketch_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_sketch_native.py) | primary | 1 | 0.36 | — | pending |
| [test_session_notifications_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_session_notifications_native.py) | primary | 1 | 0.35 | — | pending |
| [test_parametric_arc_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_parametric_arc_native.py) | primary | 1 | 0.25 | — | pending |
| [test_radius_constraints_probe.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_radius_constraints_probe.py) | primary | 1 | 0.19 | — | pending |
| [test_consumer_wall_hook_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_consumer_wall_hook_native.py) | extended | — | — | — | pending |
| [test_corner_bracket_named_operations_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_corner_bracket_named_operations_native.py) | extended | — | — | — | pending |
| [test_mitcad_adapter_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_mitcad_adapter_native.py) | retired | — | — | — | pending |
| [test_mitcad_feasibility_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_mitcad_feasibility_native.py) | retired | — | — | — | pending |
| [test_simple_mft_consumer_native.py](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/144172f29d96b5e1d531e0048fe2886f6fc8c27b/tests/backend/test_simple_mft_consumer_native.py) | extended | — | — | — | pending |

## Acceptance rule for subsequent migration

Review the actual source for each test, identify its narrowest owner and
independent assertions, preserve exact evidence consumers, and only then
choose representative primary cases versus independent extended matrices.
Maintain a mapping from every removed or changed node to replacement proof.
Do not infer ownership or redundancy solely from names, timings or imports.

## Step0081 actual ownership mapping

Ready run 47304404857 proved the initial adoption: 393 primary native nodes,
1046 units, 52 source integration cases and all evidence gates. Subsequent
migration preserves these primary cases and the existing extended scope.

| Original S80 native module | Step0081 owner | Scope |
| --- | --- | --- |
| test_session_notifications_native.py | Direct SolidCraft adapter | Primary |
| test_runtime_migration.py | Direct SolidCraft adapter | Primary |
| test_modeled_thread_migration_native.py | Direct SolidCraft adapter | Primary |
| test_radius_constraints_probe.py | Direct SolidCraft adapter | Primary |
| test_corner_bracket_named_operations_native.py | Extended consumer | Extended |
| test_consumer_wall_hook_native.py | Extended consumer | Extended |
| test_simple_mft_consumer_native.py | Extended consumer | Extended |
| test_mitcad_adapter_native.py | Retired Mitcad | Retired |
| test_mitcad_feasibility_native.py | Retired Mitcad | Retired |

The three existing extended consumer cases retain the exact independently
pinned reference bytes, parameter/edit assertions and native tolerances.
The remaining legacy tests are explicitly pending, not silently reviewed.

## Public Tube saved-edit scope

| Original Tube case | Primary proof | Full saved-edit proof |
| --- | --- | --- |
| round X | x-initial | Extended X |
| round Y | y-initial | Extended Y |
| round Z | z-saved-edits | Primary Z |
| rectangular anchor | rect-saved-edits | Primary rectangle |
| oval anchor | oval-initial | Extended oval |

The original three public documentation examples and all direct adapter Shell
geometry, true ellipse offset/opening, wall/height edits and persistence remain
primary. No composition proof refers to the relocated Tube edit matrix.
Both scopes use the same independent wall-volume formula. Complete saved-edit
matrices execute in Extended, not retired. The primary tests still observe all
initial anchor geometries and two full representative saved edit sequences.

## Step0084 source-test ownership slice

Reviewed source modules: translation intent, round dimensions, anchors,
contour transformations, named references, standard-plane frame and local
path direction (split by owner), function-root authoring and simulated body
copy. Move them to frontend, shared or source integration as appropriate.
All original executable assertions and parameterization remain; the two
integration modules adjust only the path to the root example fixtures.
No native scope or performance hold changes. The active review inventory
is generated during CI; do not treat documented functions as a count of
parameterized cases or as proof that the remaining legacy modules are reviewed.
