# SolidCraft to CBPF command comparison — S140 audit

Issue #947. SolidCraft registry at `4779e45a4dc7e81bded1b43a708281fc55cd3988`; CBPF source at `e13ef0d45088fe1edb238e3d8f03b99a656af1f3`. Join the [registry](solidcraft-command-registry-s140.md), [upstream test index](solidcraft-command-test-index-s140.md) and [CBPF source inventory](solidcraft-backend-command-references-s140.md). The [behavior matrix](solidcraft-composition-coverage-s140.md) records actual contract-level evidence.

This is a discovery matrix, not a feature-completeness percentage. Family scope is a proposed triage category, not an approved scope boundary for each command; interactive entries can occur in modeling families. A literal source lead may be a serializer, parser, stub or comment; a dynamic lead identifies reviewed command construction. A dash in the upstream column means no direct literal in the scanned test bodies, not no upstream test. Review means no matching source lead in this scan, not missing public functionality. CBPF may implement equivalent behavior via another command or several commands. The comparison does not imply that CBPF should expose every engine command.

| Proposed family scope | IDs | Direct upstream test references (IDs) | CBPF literal leads | Additional dynamic leads | Review |
| --- | ---: | ---: | ---: | ---: | ---: |
| Modeling candidate | 377 | 327 | 64 | 14 | 299 |
| Document / integration | 209 | 128 | 19 | 0 | 190 |
| Inspection / verification | 61 | 26 | 8 | 0 | 53 |
| Specialist / scope review | 218 | 127 | 2 | 0 | 216 |
| Host / interactive | 269 | 53 | 3 | 0 | 222 |

## Modeling candidate

| SolidCraft command | Registry family | Upstream test bodies / example | CBPF source lead | Triage |
| --- | --- | --- | --- | --- |
| `assembly.constraint.create` | joints::constraint | 20: [insert_joint_on_hole_rim_stays_on_plate_face_after_chamfer_and_follows_plate_translation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs#L1196) | — | Review |
| `assembly.constraint.edit` | joints::constraint | 2: [a_constraints_new_long_name_is_refused_in_the_commands_name](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_relations_tests.rs#L799) | — | Review |
| `body.collision` | component | 15: [a_collision_shape_survives_a_link_update](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L3462) | — | Review |
| `body.edge_lines` | component | 1: [a_body_hides_its_edge_lines_and_the_others_keep_theirs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L1094) | — | Review |
| `body.remove_history` | remove_history | 14: [remove_history_freezes_a_body_built_by_several_features_and_undoes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L3672) | — | Review |
| `body.triangle_edges` | component | 1: [a_mesh_body_shows_its_triangle_edges_when_set_to](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L1126) | — | Review |
| `browser.reparent` | component | 9: [reparent_items_moves_each_kind_all_or_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L737) | — | Review |
| `component.activate` | component | 457: [equal_part_numbers_share_a_row_unless_grouped_by_definition](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L78) | [commands/component.py:38](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/component.py#L38) | Literal lead |
| `component.activate.parent` | component | 1: [activate_parent_goes_up_one_level_through_the_active_placement](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L3346) | — | Review |
| `component.break_link` | component_link | 9: [the_parts_of_a_linked_assembly_stay_as_its_design_has_them_until_the_link_is_broken](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L499) | — | Review |
| `component.capture_position` | component | 61: [paste_new_nested_capture_position_and_external_moves_apply_once](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1326) | — | Review |
| `component.copies` | component_link | 1: [replace_with_link_says_why_it_takes_no_link_that_keeps_components_and_how_to_go_on](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2079) | — | Review |
| `component.copy_bodies` | component | 4: [pasted_bodies_go_into_the_component_where_the_body_is](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L1673) | — | Review |
| `component.create` | component | 472: [equal_part_numbers_share_a_row_unless_grouped_by_definition](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L78) | [commands/component.py:26](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/component.py#L26) | Literal lead |
| `component.cycle_color` | component | 1: [renamed_occurrences_refuse_and_odd_identification_colours_are_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/script_tests.rs#L1109) | — | Review |
| `component.delete` | component | 22: [update_links_follows_the_parts_a_linked_assembly_gains_moves_renames_and_loses](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L286) | — | Review |
| `component.edit_in_place` | component | — | — | Review |
| `component.extract` | component_link | 1: [what_a_link_keeps_is_changed_in_its_design_only](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L857) | — | Review |
| `component.finish_edit` | component | — | — | Review |
| `component.from_bodies` | component | 11: [reassigned_sample_plate_paste_new_preserves_complex_frozen_geometry](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L571) | — | Review |
| `component.hide_history` | component | — | — | Review |
| `component.insert_design` | component_link | 174: [inserted_design_carries_its_part_properties_into_the_bom](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L128) | — | Review |
| `component.link_mode` | component_link | 14: [each_occurrence_of_a_subassembly_is_rigid_or_flexible_and_has_its_own_pose](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L566) | — | Review |
| `component.links` | component_link | 11: [a_part_saved_again_shows_as_changed_and_the_other_part_does_not](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_reads_tests.rs#L1066) | — | Review |
| `component.list` | component | 5: [an_occurrence_type_is_one_undo_step_is_saved_and_evaluates_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L947) | [executors/assembly.py:385](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/assembly.py#L385) | Literal lead |
| `component.mirror` | component | 14: [a_mirror_image_follows_its_part_in_a_joint_drags_frames](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_reach_tests.rs#L742) | — | Review |
| `component.move_bodies` | component | 46: [body_owners_match_each_bodys_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L545) | — | Review |
| `component.move_features` | component | 14: [move_features_keeps_the_world_and_the_attachment_in_the_active_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L609) | — | Review |
| `component.move_sketches` | component | 2: [nothing_can_be_put_into_a_virtual_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2256) | — | Review |
| `component.move_sketches.to_parts` | component | 1: [sketches_to_parts_takes_a_name_that_looks_like_an_id_as_the_name](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L853) | — | Review |
| `component.paste_from_design` | component | 4: [gusset_external_support_is_reported_and_refused_across_designs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L9877) | — | Review |
| `component.paste_new` | component | 44: [equal_part_numbers_share_a_row_unless_grouped_by_definition](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L78) | — | Review |
| `component.physical_override` | component | 14: [a_physical_override_survives_a_link_update](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L3447) | — | Review |
| `component.properties` | component | 53: [the_rows_of_every_list_add_up_to_the_assembly](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1169) | — | Review |
| `component.relink` | component_link | 36: [a_route_anchor_refuses_replacement_through_an_unchanged_link_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L92) | — | Review |
| `component.rename` | component | 18: [update_links_follows_the_parts_a_linked_assembly_gains_moves_renames_and_loses](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L286) | — | Review |
| `component.replace_with_link` | component_link | 3: [replace_with_link_says_why_it_takes_no_link_that_keeps_components_and_how_to_go_on](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2079) | — | Review |
| `component.revert_position` | component | 15: [cam_capture_position_and_suppress_preserve_cam_and_follower_baselines](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_cam_tests.rs#L492) | — | Review |
| `component.set_color` | component | — | — | Review |
| `component.set_link_parameters` | component_link | — | — | Review |
| `component.show_history` | component | — | — | Review |
| `component.unlock` | component | 2: [paste_new_of_an_imported_assembly_copies_its_rigid_group](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1190) | — | Review |
| `component.update_links` | component_link | 64: [update_links_copies_root_properties](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L205) | — | Review |
| `config.activate` | config | 16: [a_part_a_configuration_switches_off_leaves_the_bill_of_materials](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L321) | [configuration.py:138](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L138) | Literal lead |
| `config.column` | config | 2: [ambiguous_component_names_are_refused_without_changing_the_session](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L219) | — | Review |
| `config.configure` | config | 20: [a_part_a_configuration_switches_off_leaves_the_bill_of_materials](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L321) | [configuration.py:70](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L70) | Literal lead |
| `config.preview` | config | — | — | Review |
| `config.row` | config | 32: [a_part_a_configuration_switches_off_leaves_the_bill_of_materials](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L321) | [configuration.py:76](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L76) | Literal lead |
| `config.rule` | config | 1: [a_row_the_rules_refuse_leaves_the_table_out](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/script_tests.rs#L343) | [configuration.py:101](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L101) | Literal lead |
| `config.rules` | config | — | — | Review |
| `config.table` | config | — | [configuration.py:71](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L71) | Literal lead |
| `config.update_from_design` | config | — | — | Review |
| `construct.axis` | construct_auto | — | — | Review |
| `construct.axis.edge` | construct | 2: [a_reference_picked_on_a_part_in_a_pose_is_refused_and_one_on_a_part_as_designed_is_kept](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1673) | — | Review |
| `construct.axis.normal_to_face` | construct | — | — | Review |
| `construct.axis.through_cylinder` | construct | — | — | Review |
| `construct.axis.two_planes` | construct | 2: [a_joint_origin_on_a_plane_or_axis_name_two_parts_share_takes_its_parts_own](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L5629) | — | Review |
| `construct.axis.two_points` | construct | 17: [cloned_datum_references_follow_the_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L976) | — | Review |
| `construct.plane` | construct_auto | — | — | Review |
| `construct.plane.along_path` | construct | — | — | Review |
| `construct.plane.at_angle` | features | 6: [component_origin_picks_use_world_geometry_and_follow_the_placement](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L73) | [commands/construction_plane.py:28](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/construction_plane.py#L28) | Literal lead |
| `construct.plane.axis_point` | construct | — | — | Review |
| `construct.plane.midplane` | construct | 1: [redefining_a_sketch_onto_a_parallel_plane_keeps_its_points_where_they_were](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L5290) | — | Review |
| `construct.plane.offset` | features | 40: [construction_plane_copy_from_second_occurrence_keeps_an_independent_face_attachment](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L463) | [commands/construction_plane.py:24](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/construction_plane.py#L24) | Literal lead |
| `construct.plane.perpendicular` | construct | 2: [component_origin_picks_use_world_geometry_and_follow_the_placement](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L73) | — | Review |
| `construct.plane.square_to_line` | construct | 1: [move_features_re_expresses_a_square_to_line_planes_picks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L640) | — | Review |
| `construct.plane.tangent` | construct | — | — | Review |
| `construct.plane.three_points` | construct | 1: [secondary_alignment_feedback_construction_and_component_axes_keep_author_identity](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs#L350) | — | Review |
| `construct.plane.two_edges` | construct | — | — | Review |
| `construct.point` | construct_auto | — | — | Review |
| `construct.point.along_path` | construct | — | — | Review |
| `construct.point.average` | construct | — | — | Review |
| `construct.point.center` | construct | 2: [secondary_construction_axis_tracks_two_associative_hole_centres](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs#L18) | — | Review |
| `construct.point.edge_plane` | construct | — | — | Review |
| `construct.point.three_planes` | construct | 1: [add_takes_out_the_names_an_older_script_gave_reference_points](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/script_tests.rs#L575) | — | Review |
| `construct.point.two_edges` | construct | — | — | Review |
| `construct.point.vertex` | construct | 7: [a_reference_picked_on_a_part_in_a_pose_is_refused_and_one_on_a_part_as_designed_is_kept](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1673) | — | Review |
| `edit.checkpoint` | edit | 11: [model_and_drawing_commands_each_run_on_their_own_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L727) | — | Review |
| `edit.redo` | edit | 248: [inserting_a_board_from_its_files_is_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L127) | — | Review |
| `edit.repeat` | edit | 1: [repeat_is_refused_outside_the_app_and_changes_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L267) | — | Review |
| `edit.restore_checkpoint` | edit | 11: [a_checkpoint_brings_back_the_drawings_and_the_one_open](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1139) | — | Review |
| `edit.undo` | edit | 585: [inserting_a_board_from_its_files_is_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L127) | — | Review |
| `expr.evaluate` | parameters | 12: [redefining_fillet_style_keeps_primary_parameter_and_downstream_references](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L770) | [executors/solid.py:493](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/solid.py#L493) | Literal lead |
| `face.delete` | features | 2: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | — | Review |
| `inspect.free_occurrences` | free_occurrences | — | — | Review |
| `inspect.interference` | joints | 29: [mirrored_countersunk_nuts_in_rails_are_contact_and_penetration_is_overlap](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L1472) | — | Review |
| `joint.as_built` | joints | 44: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | — | Review |
| `joint.cam` | joints | 16: [a_cam_tip_on_a_part_its_design_moves_into_another_component_is_still_found](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2226) | — | Review |
| `joint.create` | joints | 228: [a_joint_to_a_part_of_a_subassembly_moves_the_subassembly](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L416) | [commands/joint.py:54](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/joint.py#L54) | Literal lead |
| `joint.delete` | joints | 25: [a_joint_to_a_part_of_a_subassembly_moves_the_subassembly](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L416) | — | Review |
| `joint.drive` | joints | 187: [a_joint_to_a_part_of_a_subassembly_moves_the_subassembly](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L416) | — | Review |
| `joint.dynamics` | joints | 13: [joint_dynamics_clears_when_nothing_is_given](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L5420) | — | Review |
| `joint.edit` | joints | 77: [what_a_link_keeps_is_changed_in_its_design_only](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L857) | — | Review |
| `joint.gear` | joints | 14: [a_joint_origin_picked_in_a_second_placement_inside_a_linked_subassembly_follows_its_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2299) | — | Review |
| `joint.inspect` | joints | 23: [secondary_alignment_inspection_reports_secondary_topology](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs#L297) | [commands/joint.py:65](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/joint.py#L65) | Literal lead |
| `joint.limits` | joints | 39: [each_occurrence_of_a_subassembly_is_rigid_or_flexible_and_has_its_own_pose](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L566) | — | Review |
| `joint.list` | joints | 49: [a_loop_through_a_flexible_occurrence_moves_its_designs_joint](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L774) | — | Review |
| `joint.motion_link` | joints | 26: [a_link_touches_only_the_joints_that_are_on_its_occurrences](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L902) | — | Review |
| `joint.origin` | joints | 42: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | — | Review |
| `joint.origin_frame` | joints | 1: [an_unflagged_origin_adds_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/urdf_tests.rs#L1101) | — | Review |
| `joint.rack_pinion` | joints | 9: [an_edited_coupling_keeps_the_sizes_it_is_not_given](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_coupling_tests.rs#L124) | — | Review |
| `joint.reach` | joints | 11: [reach_moves_the_copy_of_an_occurrence_that_its_path_names](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1148) | — | Review |
| `joint.rigid_group` | joints | 5: [a_rigid_group_copies_the_design_in_none_of_its_solves](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_apply_tests.rs#L259) | — | Review |
| `joint.screw` | joints | 8: [an_edited_coupling_keeps_the_sizes_it_is_not_given](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_coupling_tests.rs#L124) | — | Review |
| `joint.solve` | joints | 31: [a_part_set_in_from_a_corner_stays_there_as_the_panel_grows](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joint_edge_tests.rs#L33) | — | Review |
| `named_selection.apply` | named_selection | — | — | Review |
| `named_selection.delete` | named_selection | — | — | Review |
| `named_selection.list` | named_selection | — | — | Review |
| `named_selection.rename` | named_selection | — | — | Review |
| `named_selection.save` | named_selection | — | — | Review |
| `named_selection.update` | named_selection | — | — | Review |
| `occurrence.align` | component | 7: [capture_position_joint_timeline_bugs_reopen_redefine_and_reverse_order](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L6382) | — | Review |
| `occurrence.copy` | component | 140: [group_children_keeps_an_inseparable_parts_purchased_children_in_its_row](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L647) | [commands/component.py:52](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/component.py#L52) | Literal lead |
| `occurrence.drag` | component | 1: [assemble_mode_blocks_geometry_commands_until_it_is_finished](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L99) | — | Review |
| `occurrence.ground` | component | 112: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | [commands/joint.py:19](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/joint.py#L19) | Literal lead |
| `occurrence.move` | component | 284: [pairs_whose_bodies_did_not_change_or_move_are_not_measured_again](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L368) | [commands/component.py:79](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/component.py#L79) | Literal lead |
| `occurrence.properties` | component | 31: [the_bill_of_materials_and_the_physical_properties_weigh_one_measurement](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1455) | — | Review |
| `occurrence.reparent` | component | 16: [update_links_keeps_the_placement_and_the_joint_of_a_part_its_design_moves_into_another_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1879) | — | Review |
| `parameters.add` | parameters | 263: [a_part_number_follows_the_count_it_is_built_from](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2402) | [commands/parameters.py:20](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/parameters.py#L20) | Literal lead |
| `parameters.change` | parameters | 418: [a_virtual_component_is_listed_with_its_quantity_and_weighs_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2204) | [commands/parameters.py:38](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/parameters.py#L38) | Literal lead |
| `parameters.comment` | parameters | 2: [favorites_comments_and_completion](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L411) | — | Review |
| `parameters.complete` | parameters | 5: [mass_volume_and_area_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L174) | — | Review |
| `parameters.delete` | parameters | 18: [a_virtual_component_is_listed_with_its_quantity_and_weighs_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2204) | — | Review |
| `parameters.export` | parameters | 11: [mass_volume_and_area_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L174) | — | Review |
| `parameters.favorite` | parameters | 3: [favorites_comments_and_completion](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L411) | — | Review |
| `parameters.graph` | parameters | 3: [deleting_a_used_parameter_lists_its_users](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L272) | — | Review |
| `parameters.import` | parameters | 25: [mass_volume_and_area_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L174) | — | Review |
| `parameters.list` | parameters | 39: [a_body_that_changed_shape_is_measured_again](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L401) | — | Review |
| `parameters.move` | parameters | 2: [user_parameters_reorder_with_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L1289) | — | Review |
| `parameters.name_driven` | parameters | 1: [an_unnamed_driven_dimension_is_named_later_with_parameters_name_driven](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L1932) | — | Review |
| `parameters.rename` | parameters | 35: [a_virtual_component_is_listed_with_its_quantity_and_weighs_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2204) | — | Review |
| `parameters.users` | parameters | 15: [parameters_commands_track_pending_joint_bases_before_capture](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L6065) | — | Review |
| `plastic.assign_rule` | plastic | 1: [a_renamed_pattern_copy_keeps_what_the_design_holds_under_its_name](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L6705) | — | Review |
| `plastic.boss` | plastic | — | [commands/plastic.py:36](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/plastic.py#L36) | Dynamic lead |
| `plastic.lip` | plastic | — | [commands/plastic.py:36](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/plastic.py#L36) | Dynamic lead |
| `plastic.manage_rules` | plastic | 4: [redefine_rejects_sheet_exports_before_they_touch_any_files](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L633) | — | Review |
| `plastic.rest` | plastic | — | [commands/plastic.py:36](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/plastic.py#L36) | Dynamic lead |
| `plastic.rules` | plastic | 2: [rules_and_canvases_follow_a_renamed_parameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L319) | — | Review |
| `plastic.snap_fit` | plastic | — | [commands/plastic.py:36](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/plastic.py#L36) | Dynamic lead |
| `select.all` | edit | 4: [placed_images_can_be_selected_and_deleted_with_shared_commands](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs#L358) | — | Review |
| `select.boundary` | edit | 2: [select_boundary_takes_the_rim_of_a_face_set_and_leaves_its_holes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L3335) | — | Review |
| `select.clear` | edit | 6: [model_and_drawing_commands_each_run_on_their_own_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L727) | — | Review |
| `select.edge_loop` | edit | 1: [select_edge_loop_takes_the_rim_of_a_pocket_from_one_edge](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L3410) | — | Review |
| `select.filter` | edit | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `select.invert` | edit | 3: [select_invert_swaps_each_kind_within_its_body_and_keeps_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L1949) | — | Review |
| `select.mode` | edit | 2: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `select.parallel_edges` | edit | 1: [select_parallel_edges_takes_a_box_edges_four_parallels_and_refuses_a_curved_edge](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2124) | — | Review |
| `select.same_look` | edit | 1: [select_same_look_uses_resolved_looks_without_document_history_edits_and_refuses_hostile_input](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2032) | — | Review |
| `select.set` | edit | 39: [placed_images_can_be_selected_and_deleted_with_shared_commands](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs#L358) | — | Review |
| `select.sharp_edges` | edit | 1: [select_sharp_edges_takes_creases_over_the_angle_and_never_a_rounds_tangent_edges](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2073) | — | Review |
| `selection.delete` | delete | 43: [the_assembly_sheets_item_numbers_hold_through_edits_undo_and_reopening](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2472) | — | Review |
| `sheet.bead` | sheet | 3: [beads_that_cannot_be_pressed_are_refused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_bead_tests.rs#L127) | — | Review |
| `sheet.convert` | sheet | 53: [rules_and_canvases_follow_a_renamed_parameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L319) | — | Review |
| `sheet.corner_join` | sheet | 1: [a_converted_corner_joins_as_the_same_flanged_corner_does](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_convert_tests.rs#L1134) | — | Review |
| `sheet.export_bend_table` | sheet | 8: [redefine_rejects_sheet_exports_before_they_touch_any_files](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L633) | — | Review |
| `sheet.export_dxf` | sheet | 61: [redefine_rejects_sheet_exports_before_they_touch_any_files](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L633) | — | Review |
| `sheet.flange` | sheet | 266: [copied_sheet_base_targets_its_own_sketch_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L307) | [commands/sheet_metal.py:75](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L75) | Literal lead |
| `sheet.flat_pattern` | sheet | 30: [perforated_sheet_hole_a_later_fold_runs_through_weighs_as_the_same_hole_cut_and_folded](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L445) | [executors/sheet_metal.py:106](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/sheet_metal.py#L106) | Literal lead |
| `sheet.fold` | sheet | 78: [perforated_sheet_centroid_follows_a_folded_panel_and_unfolds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L277) | [commands/sheet_metal.py:127](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L127) | Literal lead |
| `sheet.hardware` | sheet | 20: [a_callout_follows_the_record_and_a_deleted_hardware_makes_it_lost](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_hardware_callout_tests.rs#L94) | — | Review |
| `sheet.hem` | sheet | 15: [a_hem_turns_back_under_a_thickened_plate](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_convert_tests.rs#L917) | [commands/sheet_metal.py:201](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L201) | Literal lead |
| `sheet.jog` | sheet | — | — | Review |
| `sheet.manage_rules` | sheet | 107: [perforated_sheet_holes_beside_a_bends_end_level_with_its_zone_are_cylinders_on_their_panel](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L513) | [commands/sheet_metal.py:22](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L22) | Literal lead |
| `sheet.measure_body` | sheet | 4: [a_plate_with_a_modelled_thread_through_it_is_recognized_with_a_plain_hole](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_convert_tests.rs#L2647) | — | Review |
| `sheet.path_flange` | sheet | 3: [a_path_flange_follows_its_path](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L1406) | [commands/sheet_metal.py:246](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L246) | Literal lead |
| `sheet.perforate` | sheet | 17: [perforated_sheet_centroid_follows_a_folded_panel_and_unfolds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L277) | [commands/sheet_metal.py:279](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sheet_metal.py#L279) | Literal lead |
| `sheet.recognize` | sheet | 46: [a_shelled_tray_keeps_its_walls_and_unfolds_by_the_k_factor](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_convert_tests.rs#L169) | — | Review |
| `sheet.refold` | sheet | 123: [perforated_sheet_hole_a_later_fold_runs_through_weighs_as_the_same_hole_cut_and_folded](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L445) | — | Review |
| `sheet.rule_library` | sheet | 1: [library_rules_keep_the_values_given_beside_them_and_refuse_what_the_library_lacks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L690) | — | Review |
| `sheet.rules` | sheet | 10: [redefine_rejects_sheet_exports_before_they_touch_any_files](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L633) | [executors/sheet_metal.py:55](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/sheet_metal.py#L55) | Literal lead |
| `sheet.tab` | sheet | — | — | Review |
| `sheet.unfold` | sheet | 150: [perforated_sheet_centroid_follows_a_folded_panel_and_unfolds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L277) | — | Review |
| `sketch.arc.center_point` | sketch | 85: [each_kind_of_sketch_dimension_comes_in_as_its_drawing_dimension](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_model_dimensions_tests.rs#L129) | — | Review |
| `sketch.arc.tangent` | sketch_create | 8: [sheet_batch_blend_tangent_arc_centerlines_and_infinite_are_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4552) | [commands/sketch.py:455](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L455) | Literal lead |
| `sketch.arc.three_point` | sketch | 62: [sheet_next_snap_directives_cannot_modify_an_active_model_sketch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3025) | [commands/sketch.py:488](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L488) | Literal lead |
| `sketch.auto_constrain` | sketch_constraints | 8: [a_failed_auto_constrain_keeps_the_stored_sketch_consistent](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L1115) | — | Review |
| `sketch.auto_constrain_from_datum` | sketch_constraints | 1: [auto_constrain_dimensions_construction_curves_without_moving_them](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L413) | — | Review |
| `sketch.auto_project` | sketch_project | 2: [auto_project_can_be_turned_off](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L509) | — | Review |
| `sketch.blend_curve` | sketch_create | 4: [sheet_batch_blend_tangent_arc_centerlines_and_infinite_are_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4552) | — | Review |
| `sketch.break` | sketch_modify | 44: [sheet_batch_move_scale_break_trim_and_drag_publish_only_the_selected_drawing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4296) | — | Review |
| `sketch.break_link` | sketch_project | 6: [wire_frame_include_other_component_refresh_break_lost_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L129) | — | Review |
| `sketch.cancel` | sketch | 22: [canonical_finish_and_cancel_target_the_parked_edit_and_keep_the_focused_receiver](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1760) | — | Review |
| `sketch.centerline` | sketch_create | 8: [sheet_batch_blend_tangent_arc_centerlines_and_infinite_are_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4552) | — | Review |
| `sketch.chain` | sketch | 5: [sheet_reviewer_chain_and_solve_are_paper_owned_read_only_queries](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4044) | — | Review |
| `sketch.chamfer.distance_angle` | sketch_modify | 9: [sheet_batch_fillet_chamfer_and_rounded_rectangle_are_drawing_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4381) | — | Review |
| `sketch.chamfer.equal_distance` | sketch_modify | 23: [sheet_batch_fillet_chamfer_and_rounded_rectangle_are_drawing_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4381) | — | Review |
| `sketch.chamfer.two_distance` | sketch_modify | 10: [sheet_batch_fillet_chamfer_and_rounded_rectangle_are_drawing_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4381) | — | Review |
| `sketch.circle.center` | sketch | 306: [paste_new_copies_a_component_whose_sketch_sits_on_its_own_extruded_face](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1232) | [commands/sketch.py:137](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L137) | Literal lead |
| `sketch.circle.three_point` | sketch | 4: [sheet_next_circles_keep_analytic_centres_radii_and_paper_units](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3068) | — | Review |
| `sketch.circle.three_tangent` | sketch_create | 2: [sheet_batch_command_capability_matrix_refuses_unsafe_record_families](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4618) | — | Review |
| `sketch.circle.two_point` | sketch | 5: [sheet_next_circles_keep_analytic_centres_radii_and_paper_units](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3068) | — | Review |
| `sketch.circle.two_tangent` | sketch_create | 4: [sheet_batch_tangent_circle_read_only_source_and_reference_refusal](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4588) | — | Review |
| `sketch.conic` | sketch_create | 24: [sheet_sketch_statuses_and_supported_strokes_reach_the_export](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L1658) | — | Review |
| `sketch.constrainer` | sketch_constraints | 1: [smart_constrain_and_driven_toggle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L519) | — | Review |
| `sketch.constraint.coincident` | sketch | 80: [sheet_reviewer_coincident_points_are_owned_idempotent_and_undoable](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3947) | — | Review |
| `sketch.constraint.collinear` | sketch | 6: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.concentric` | sketch | 9: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.curvature` | sketch_constraints | 2: [curvature_polygon_arc_length_linear_diameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L222) | — | Review |
| `sketch.constraint.equal` | sketch | 23: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.fix` | sketch | 126: [sheet_reviewer_fix_and_symmetry_keep_model_and_drawing_history_separate](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3714) | [commands/sketch.py:548](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L548) | Literal lead |
| `sketch.constraint.horizontal` | sketch | 7: [horizontal_vertical_preselection_takes_a_splines_own_tangent_handle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2723) | — | Review |
| `sketch.constraint.horizontal_vertical` | sketch | 41: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | [commands/sketch.py:373](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L373) | Literal lead |
| `sketch.constraint.midpoint` | sketch | 18: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.parallel` | sketch | 21: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.perpendicular` | sketch | 13: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.pierce` | sketch_pierce | — | — | Review |
| `sketch.constraint.polygon` | sketch_constraints | 2: [curvature_polygon_arc_length_linear_diameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L222) | — | Review |
| `sketch.constraint.symmetry` | sketch | 34: [sheet_reviewer_fix_and_symmetry_keep_model_and_drawing_history_separate](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3714) | — | Review |
| `sketch.constraint.tangent` | sketch | 23: [sheet_reviewer_shared_geometric_constraints_keep_drawing_local_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3544) | — | Review |
| `sketch.constraint.vertical` | sketch | 6: [horizontal_vertical_preselection_takes_a_splines_own_tangent_handle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2723) | — | Review |
| `sketch.construction` | sketch | 15: [sheet_reviewer_construction_toggle_is_one_drawing_edit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3808) | [commands/sketch_pattern.py:53](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch_pattern.py#L53) | Literal lead |
| `sketch.create` | sketch | 972: [equal_parts_modelled_apart_have_one_mass](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1480) | [commands/sketch.py:29](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L29) | Literal lead |
| `sketch.crosshairs` | sketch_construction | 1: [coordinate_crosshairs_add_two_fixed_construction_lines_through_the_origin](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_infinite_tests.rs#L654) | — | Review |
| `sketch.delete` | sketch | 62: [sheet_fill_loss_retains_the_last_region_reopens_and_refuses_export_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2306) | — | Review |
| `sketch.detach_point` | sketch | 4: [detach_point_refuses_a_mirrored_curve_in_a_closed_group](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3719) | — | Review |
| `sketch.dimension` | sketch | 228: [annotation_check_lists_a_frame_on_a_dimension_that_measures_no_feature_of_size](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L409) | [commands/sketch.py:563](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L563) | Literal lead |
| `sketch.dimension_text` | sketch | 4: [sheet_reviewer_reference_dimension_measures_paper_mm_and_tracks_drawing_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3877) | — | Review |
| `sketch.dimension_tolerance` | sketch | 3: [a_sketch_dimension_carries_a_tolerance_typed_once](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L480) | — | Review |
| `sketch.drag` | sketch | 63: [sheet_editor_commands_and_refusals_do_not_evaluate_a_stale_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2957) | — | Review |
| `sketch.drag_end` | sketch | 17: [sheet_batch_command_capability_matrix_refuses_unsafe_record_families](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4618) | — | Review |
| `sketch.draw.dimensioned` | sketch | 17: [sheet_batch_dimensioned_creation_respects_paper_units_and_owner](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4435) | [commands/sketch.py:255](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L255) | Literal lead |
| `sketch.edit` | sketch | 96: [sheet_records_do_not_redirect_the_shared_model_sketch_store](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1593) | — | Review |
| `sketch.edit_text` | sketch_create | 13: [sheet_batch_command_capability_matrix_refuses_unsafe_record_families](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4618) | — | Review |
| `sketch.ellipse` | sketch_create | 46: [exact_sheet_freeforms_match_the_scene_schema_and_export_via_shared_grid](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L1737) | [commands/sketch.py:203](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L203) | Literal lead |
| `sketch.equation_curve` | sketch_equation | 24: [a_point_placed_by_an_expression_says_so_unfixes_and_refuses_a_move](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2750) | — | Review |
| `sketch.equation_curve.edit` | sketch_equation | 10: [an_edit_changes_the_formulas_and_keeps_the_joined_ends](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_equation_tests.rs#L145) | — | Review |
| `sketch.extend` | sketch_modify | 49: [sheet_batch_extend_and_path_trim_keep_paper_geometry_without_model_pruning](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4346) | — | Review |
| `sketch.fillet` | sketch_modify | 85: [sheet_batch_fillet_chamfer_and_rounded_rectangle_are_drawing_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4381) | [commands/sketch.py:534](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L534) | Literal lead |
| `sketch.finish` | sketch | 950: [equal_parts_modelled_apart_have_one_mass](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1480) | [commands/sketch.py:579](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L579) | Literal lead |
| `sketch.finish_auto_constrain` | sketch_constraints | 3: [auto_constrain_fully_constrains_a_rough_sketch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L366) | — | Review |
| `sketch.fit_curves_to_section` | sketch_project | 1: [fit_curves_to_a_mesh_section](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L1628) | — | Review |
| `sketch.freeze_link` | sketch_links | 9: [freeze_holds_the_geometry_and_resume_follows_again](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L240) | — | Review |
| `sketch.glyphs` | sketch_constraints | 5: [a_design_stored_with_other_values_still_rebuilds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L1056) | — | Review |
| `sketch.group.close` | sketch_group | 7: [a_group_takes_one_size_when_free_and_none_when_rigid](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3015) | — | Review |
| `sketch.group.make` | sketch_group | 11: [group_members_refuse_edits_that_would_change_them_alone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3045) | — | Review |
| `sketch.group.open` | sketch_group | 10: [a_group_takes_one_size_when_free_and_none_when_rigid](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3015) | — | Review |
| `sketch.group.properties` | sketch_group | 3: [group_members_refuse_edits_that_would_change_them_alone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3045) | — | Review |
| `sketch.group.ungroup` | sketch_group | 3: [ungroup_and_delete_turn_a_group_back_into_plain_geometry](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2979) | — | Review |
| `sketch.include_3d` | sketch_project | 11: [wire_frame_include_other_component_refresh_break_lost_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L129) | — | Review |
| `sketch.infinite` | sketch_create | 10: [sheet_batch_blend_tangent_arc_centerlines_and_infinite_are_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4552) | — | Review |
| `sketch.intersect` | sketch_project | 16: [projection_from_a_later_sketch_explains_timeline_order_without_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L324) | — | Review |
| `sketch.intersection_curve` | sketch_project | 8: [projection_from_a_later_sketch_explains_timeline_order_without_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L324) | — | Review |
| `sketch.isoparametric_curve` | sketch_project | 1: [isoparametric_curves_of_a_cylinder](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L2216) | — | Review |
| `sketch.line` | sketch | 740: [a_surface_body_through_a_solid_is_unchecked_not_clear](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L1961) | [commands/sketch.py:423](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L423) | Literal lead |
| `sketch.line.midpoint` | sketch_create | 7: [sheet_batch_new_2d_creators_preserve_paper_records_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4516) | — | Review |
| `sketch.link_visibility` | sketch_links | 3: [hiding_a_link_changes_only_what_is_shown](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L215) | — | Review |
| `sketch.loose_ends` | sketch_ends | — | — | Review |
| `sketch.loose_ends.tie` | sketch_ends | — | — | Review |
| `sketch.merge_lines` | sketch_merge_lines | 9: [a_run_of_three_pieces_becomes_one_line](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_merge_lines_tests.rs#L44) | — | Review |
| `sketch.mirror` | sketch_modify | 16: [sheet_batch_modify_refuses_foreign_owner_and_unpersisted_families_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4483) | [executors/sketch.py:444](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/sketch.py#L444) | Literal lead |
| `sketch.move` | sketch_modify | 58: [sheet_batch_move_scale_break_trim_and_drag_publish_only_the_selected_drawing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4296) | — | Review |
| `sketch.move_point` | sketch | 28: [sheet_reviewer_point_move_is_paper_mm_one_drawing_step_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4137) | — | Review |
| `sketch.move_points` | sketch | 3: [a_point_placed_by_an_expression_says_so_unfixes_and_refuses_a_move](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2750) | — | Review |
| `sketch.offset` | sketch_modify | 81: [sheet_batch_modify_refuses_foreign_owner_and_unpersisted_families_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4483) | — | Review |
| `sketch.offset.break` | sketch_modify | 6: [certified_offset_follows_dimension_drag_reopen_break_and_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_modify_tests.rs#L4379) | — | Review |
| `sketch.options` | sketch | 104: [sheet_reviewer_palette_options_are_drawing_local_and_undoable](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4099) | — | Review |
| `sketch.pattern.circular` | sketch_modify | 23: [sheet_batch_modify_refuses_foreign_owner_and_unpersisted_families_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4483) | [translators/sketch_pattern.py:58](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/translators/sketch_pattern.py#L58) | Literal lead |
| `sketch.pattern.rectangular` | sketch_modify | 28: [sheet_batch_modify_refuses_foreign_owner_and_unpersisted_families_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4483) | [translators/sketch_pattern.py:50](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/translators/sketch_pattern.py#L50) | Literal lead |
| `sketch.point` | sketch | 112: [sheet_records_do_not_redirect_the_shared_model_sketch_store](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1593) | [commands/hole.py:61](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/hole.py#L61) | Literal lead |
| `sketch.point.divide` | sketch_divide | 1: [breaking_a_spline_with_points_at_a_divide_point_ends_both_pieces_on_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_modify_tests.rs#L1121) | — | Review |
| `sketch.polygon.circumscribed` | sketch | 8: [sheet_next_polygon_commands_keep_analytic_paper_geometry_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3271) | [commands/sketch.py:252](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L252) | Literal lead |
| `sketch.polygon.edge` | sketch | 3: [sheet_next_polygon_commands_keep_analytic_paper_geometry_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3271) | — | Review |
| `sketch.polygon.inscribed` | sketch | 11: [sheet_next_polygon_commands_keep_analytic_paper_geometry_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3271) | — | Review |
| `sketch.project` | sketch_project | 101: [thinned_cache_final_only_pins_dropped_link_names_like_full_path](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_reads_tests.rs#L468) | — | Review |
| `sketch.project_to_surface` | sketch_project | 6: [corner_tools_refuse_all_spatial_curves_with_an_unsupported_message](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_modify_tests.rs#L7086) | — | Review |
| `sketch.rectangle.center` | sketch | 32: [sheet_next_rectangle_variants_keep_their_constraints_and_construction_geometry](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3132) | [commands/sketch.py:121](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L121) | Literal lead |
| `sketch.rectangle.edge_center` | sketch | — | — | Review |
| `sketch.rectangle.rounded` | sketch | 8: [sheet_batch_fillet_chamfer_and_rounded_rectangle_are_drawing_local](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4381) | [commands/sketch.py:186](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L186) | Literal lead |
| `sketch.rectangle.three_point` | sketch | 2: [sheet_next_rectangle_variants_keep_their_constraints_and_construction_geometry](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3132) | — | Review |
| `sketch.rectangle.two_point` | sketch | 389: [equal_parts_modelled_apart_have_one_mass](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1480) | — | Review |
| `sketch.references` | sketch_links | 9: [hiding_a_link_changes_only_what_is_shown](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L215) | — | Review |
| `sketch.remove_link` | sketch_links | 4: [removing_a_link_removes_its_geometry_and_constraints_but_break_keeps_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L180) | — | Review |
| `sketch.repair_link` | sketch_links | 8: [a_repaired_auto_projected_border_follows_its_new_source](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L341) | — | Review |
| `sketch.resume_link` | sketch_links | 5: [freeze_holds_the_geometry_and_resume_follows_again](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L240) | — | Review |
| `sketch.scale` | sketch_modify | 11: [sheet_batch_move_scale_break_trim_and_drag_publish_only_the_selected_drawing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4296) | — | Review |
| `sketch.set_color` | sketch | — | — | Review |
| `sketch.slot.arc_center` | sketch_create | 5: [sheet_batch_new_2d_creators_preserve_paper_records_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4516) | [commands/sketch.py:348](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L348) | Dynamic lead |
| `sketch.slot.arc_three_point` | sketch_create | 4: [sheet_batch_new_2d_creators_preserve_paper_records_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4516) | [commands/sketch.py:348](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L348) | Dynamic lead |
| `sketch.slot.center_point` | sketch_create | 8: [sheet_batch_new_2d_creators_preserve_paper_records_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4516) | [commands/sketch.py:311](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L311) | Dynamic lead |
| `sketch.slot.center_to_center` | sketch | 9: [sheet_next_slots_keep_tangent_caps_and_drawing_local_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3396) | [commands/sketch.py:311](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L311) | Dynamic lead |
| `sketch.slot.overall` | sketch | 9: [sheet_next_slots_keep_tangent_caps_and_drawing_local_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L3396) | [commands/sketch.py:311](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L311) | Dynamic lead |
| `sketch.snap` | sketch_constraints | 1: [glyphs_and_snaps](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L331) | — | Review |
| `sketch.solve` | sketch | 7: [sheet_reviewer_chain_and_solve_are_paper_owned_read_only_queries](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4044) | — | Review |
| `sketch.spline.control_knots` | sketch_create | — | — | Review |
| `sketch.spline.control_point` | sketch_create | 39: [sheet_batch_new_2d_creators_preserve_paper_records_and_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4516) | — | Review |
| `sketch.spline.control_point_5` | sketch_create | 8: [exact_sheet_freeforms_match_the_scene_schema_and_export_via_shared_grid](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L1737) | — | Review |
| `sketch.spline.control_polygon` | sketch_create | — | — | Review |
| `sketch.spline.fit_point` | sketch_create | 76: [sheet_sketch_statuses_and_supported_strokes_reach_the_export](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L1658) | — | Review |
| `sketch.spline.fit_tolerance` | sketch_create | — | — | Review |
| `sketch.spline.handles` | sketch_create | 7: [tangent_on_a_two_point_spline_between_projections_explains_how_to_bend_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2563) | — | Review |
| `sketch.spline.insert_point` | sketch_create | 3: [group_members_and_held_dimensions_refuse_changes_that_would_do_nothing_or_break_them](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3587) | — | Review |
| `sketch.spline.remove_point` | sketch_create | 3: [group_members_and_held_dimensions_refuse_changes_that_would_do_nothing_or_break_them](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3587) | — | Review |
| `sketch.spline.reset_handles` | sketch_create | 1: [group_members_and_held_dimensions_refuse_changes_that_would_do_nothing_or_break_them](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3587) | — | Review |
| `sketch.spline.reverse` | sketch_create | 1: [a_reversed_spline_runs_the_other_way_along_the_same_path](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_modify_tests.rs#L3576) | — | Review |
| `sketch.spun_profile` | sketch_project | 1: [three_d_sketch_curves](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L1905) | — | Review |
| `sketch.text` | sketch_create | 43: [sheet_batch_command_capability_matrix_refuses_unsafe_record_families](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4618) | [commands/sketch.py:95](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sketch.py#L95) | Literal lead |
| `sketch.toggle_diameter` | sketch_constraints | 3: [a_distance_from_a_construction_line_toggles_to_a_diameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L273) | — | Review |
| `sketch.toggle_driven` | sketch_constraints | 13: [driven_dimension_parameter_rejects_cycles_forward_refs_and_mutations](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L2063) | — | Review |
| `sketch.transform` | sketch_modify | 16: [a_group_moves_turns_and_scales_as_one](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3393) | — | Review |
| `sketch.trim` | sketch_modify | 58: [sheet_batch_move_scale_break_trim_and_drag_publish_only_the_selected_drawing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4296) | — | Review |
| `sketch.trim.path` | sketch_modify | 6: [sheet_batch_extend_and_path_trim_keep_paper_geometry_without_model_pruning](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L4346) | — | Review |
| `sketch.unlink_curve_group` | sketch | 2: [detach_and_unlink_refuse_a_closed_groups_member](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3773) | — | Review |
| `sketch.update_references` | sketch_links | 19: [construction_takes_projections_out_of_profiles_and_survives_moves_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs#L117) | — | Review |
| `solid.align` | features_more | 11: [imported_and_aligned_faces_are_named_from_exact_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L982) | [commands/align.py:34](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/align.py#L34) | Literal lead |
| `solid.boundary_fill` | features_more | — | — | Review |
| `solid.bounding_solid` | features | 6: [an_envelope_stands_in_for_its_components_bodies_when_asked](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/interference_tests.rs#L234) | — | Review |
| `solid.box` | features | 1207: [inserting_a_board_from_its_files_is_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L127) | [commands/box.py:62](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/box.py#L62) | Literal lead |
| `solid.cell_grid` | cell_grid | 1: [a_rib_or_raised_cell_grid_apart_from_its_body_says_it_left_pieces](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L5604) | — | Review |
| `solid.chamfer` | features | 46: [a_pin_a_hair_off_its_hole_shares_its_crescent](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L459) | [commands/edge_modifier.py:62](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/edge_modifier.py#L62) | Dynamic lead |
| `solid.coil` | features_more | 33: [pasted_coil_and_datum_keep_the_selected_ancestor_occurrences](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1033) | — | Review |
| `solid.combine` | features | 34: [a_small_gap_in_an_inside_corner_is_not_contact](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L299) | [commands/combine.py:29](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/combine.py#L29) | Literal lead |
| `solid.cone` | features | 4: [mirrored_countersunk_nuts_in_rails_are_contact_and_penetration_is_overlap](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L1472) | [commands/cone.py:44](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/cone.py#L44) | Literal lead |
| `solid.cylinder` | features | 290: [a_phantom_counts_what_it_holds_in_its_parent_merged_with_the_same_parts](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L732) | [commands/cylinder.py:42](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/cylinder.py#L42) | Literal lead |
| `solid.dogbone` | dogbone | 1: [edge_index_random_picks_give_the_same_points_body_and_errors](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs#L1036) | — | Review |
| `solid.dome` | features_more | 5: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | — | Review |
| `solid.draft` | features | 15: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | — | Review |
| `solid.emboss` | features_more | 55: [selected_second_occurrence_emboss_copy_remaps_target_and_author_paths_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L419) | — | Review |
| `solid.extrude` | features | 390: [the_issue_bracket_pins_overlap_and_the_short_upright](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_picture_tests.rs#L165) | [commands/extrude.py:73](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/extrude.py#L73) | Literal lead |
| `solid.fillet` | features | 139: [a_pin_seated_line_to_line_in_its_bushing_is_measured](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L425) | [commands/edge_modifier.py:62](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/edge_modifier.py#L62) | Dynamic lead |
| `solid.finger_joint` | features | — | — | Review |
| `solid.hole` | features | 108: [mirrored_countersunk_nuts_in_rails_are_contact_and_penetration_is_overlap](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L1472) | [commands/hole.py:50](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/hole.py#L50) | Literal lead |
| `solid.loft` | features | 28: [a_loft_from_a_turned_sub_components_face_joins_it_from_the_top_level](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L336) | [commands/loft.py:41](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/loft.py#L41) | Literal lead |
| `solid.loft.handles` | loft_handles | 1: [a_loft_through_a_closed_spline_shows_the_square_corners_on_every_section](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L7516) | — | Review |
| `solid.mirror` | features | 100: [relink_of_one_placement_names_the_patterns_and_mirrors_it_breaks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L1616) | [commands/mirror.py:37](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/mirror.py#L37) | Literal lead |
| `solid.move` | features | 86: [a_thin_overlap_with_a_large_plate_is_measured_in_full](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L251) | [commands/move.py:26](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/move.py#L26) | Literal lead |
| `solid.offset_face` | features | 23: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | — | Review |
| `solid.pattern.circular` | features | 52: [relink_of_one_placement_preserves_rectangular_circular_and_mirror_copies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L1666) | [commands/pattern.py:55](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/pattern.py#L55) | Dynamic lead |
| `solid.pattern.path` | features | 22: [pattern_on_path_spacing_extent_and_flip](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L668) | [commands/pattern.py:55](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/pattern.py#L55) | Dynamic lead |
| `solid.pattern.rectangular` | features | 172: [renamed_pattern_outputs_and_later_body_operands_follow_clone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L333) | [commands/pattern.py:55](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/pattern.py#L55) | Dynamic lead |
| `solid.pipe` | features | 10: [associative_trace_follows_a_resized_picked_face_and_keeps_downstream_paths_current](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3691) | — | Review |
| `solid.press_pull` | features | 3: [remove_history_again_and_again_reopens_the_same_body_every_time](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L3822) | — | Review |
| `solid.remove` | features_more | 11: [relink_sync_names_batches_multi_body_and_preserves_refs_and_warnings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L4571) | [commands/mirror.py:57](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/mirror.py#L57) | Literal lead |
| `solid.replace_face` | features_more | 3: [replace_face_moves_the_named_body_of_a_flush_face_and_warns_for_an_unnamed_one](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/face_tests.rs#L893) | — | Review |
| `solid.revolve` | features | 28: [equal_parts_modelled_apart_have_one_mass](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1480) | [commands/revolve.py:47](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/revolve.py#L47) | Literal lead |
| `solid.rib` | features_more | 16: [rib_to_the_next_face_fills_the_corner](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L490) | — | Review |
| `solid.scale` | features | — | — | Review |
| `solid.shell` | features | 16: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | [commands/shell.py:35](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/shell.py#L35) | Literal lead |
| `solid.sphere` | features | 30: [distances_are_exact_on_edges_and_curved_faces](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L92) | [commands/sphere.py:38](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/sphere.py#L38) | Literal lead |
| `solid.split_body` | features | 1: [a_feature_drawn_by_a_split_and_aligned_plate_is_not_covered](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L1007) | — | Review |
| `solid.split_face` | features | 7: [paste_new_copies_face_features_that_name_no_body](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1281) | — | Review |
| `solid.sweep` | features | 10: [sweep_join_refuses_a_sketch_face_body_whose_placement_is_hidden](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L3419) | — | Review |
| `solid.tab_slot` | tab_slot | — | — | Review |
| `solid.thread` | features | 18: [linked_cosmetic_threads_on_split_bodies_warn_instead_of_duplicating_records](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L235) | — | Review |
| `solid.torus` | features | 3: [offset_face_half_torus_flat_face_outward_inward_and_past_minor_radius](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/face_tests.rs#L1049) | [commands/torus.py:40](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/torus.py#L40) | Literal lead |
| `solid.transform_face` | features | 4: [remove_history_again_and_again_reopens_the_same_body_every_time](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L3822) | — | Review |
| `solid.vertex_chamfer` | vertex_chamfer | — | — | Review |
| `solid.web` | features_more | 2: [a_rib_depth_or_align_angle_given_as_no_number_is_refused_naming_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L507) | — | Review |
| `solid.wedge` | features | 1: [editing_a_moved_wedge_keeps_its_turn](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L1026) | — | Review |
| `surface.loft.handles` | loft_handles | — | — | Review |
| `timeline.compute_all` | edit | 9: [linked_subassembly_with_rotated_part_detects_rib_overlap_and_touching_face](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L747) | — | Review |
| `timeline.delete` | edit | 78: [deleting_an_independent_base_keeps_the_copied_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L82) | — | Review |
| `timeline.dependents` | edit | 2: [the_dependents_check_leaves_the_delete_its_results](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L1452) | — | Review |
| `timeline.edit` | edit | 90: [an_edited_body_transfer_cannot_take_a_body_out_of_a_component_a_link_keeps](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1970) | — | Review |
| `timeline.group` | edit | 19: [relink_of_one_placement_keeps_timeline_groups_contiguous_and_patterns_intact](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L1804) | — | Review |
| `timeline.inspect` | edit | 25: [timeline_keys_distinguish_numeric_names_from_ids](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L1259) | [configuration.py:57](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L57) | Literal lead |
| `timeline.move_many` | edit | 11: [timeline_move_many_is_atomic_and_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L1030) | — | Review |
| `timeline.move_to_group` | edit | 5: [timeline_folders_are_command_backed_saved_undoable_and_follow_feature_ids](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L833) | — | Review |
| `timeline.play` | edit | 1: [history_playback_is_a_typed_display_request_without_history_edits](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L150) | — | Review |
| `timeline.redefine` | edit | 111: [editing_a_moved_box_keeps_its_turn_and_its_bore](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L994) | — | Review |
| `timeline.rename` | edit | 20: [timeline_folders_are_command_backed_saved_undoable_and_follow_feature_ids](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L833) | — | Review |
| `timeline.rename_group` | edit | 3: [timeline_folders_are_command_backed_saved_undoable_and_follow_feature_ids](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L833) | — | Review |
| `timeline.reorder` | edit | 26: [a_dimension_says_its_feature_failed_or_is_suppressed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L2202) | — | Review |
| `timeline.reorder_many` | edit | 7: [timeline_reorders_selected_features_as_one_block_and_removes_folders_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L933) | — | Review |
| `timeline.roll_to` | edit | 41: [move_features_refusals_change_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L696) | — | Review |
| `timeline.roll_to_end` | edit | 2: [history_steps_are_commands_moving_the_marker_one_feature](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L207) | — | Review |
| `timeline.roll_to_start` | edit | 1: [history_steps_are_commands_moving_the_marker_one_feature](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L207) | — | Review |
| `timeline.rollback` | edit | 42: [suppressed_and_rolled_back_features_are_not_applicable](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L957) | — | Review |
| `timeline.step_back` | edit | 1: [history_steps_are_commands_moving_the_marker_one_feature](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L207) | — | Review |
| `timeline.step_forward` | edit | 1: [history_steps_are_commands_moving_the_marker_one_feature](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L207) | — | Review |
| `timeline.suppress` | edit | 85: [paste_new_with_uncaptured_pending_move_and_world_capture_preserves_once](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L1442) | [executors/solid.py:425](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/solid.py#L425) | Literal lead |
| `timeline.ungroup` | edit | 6: [timeline_folders_are_command_backed_saved_undoable_and_follow_feature_ids](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L833) | — | Review |
| `ui.appBarCustomize` | edit | 1: [app_bar_customize_validates_without_opening_or_changing_a_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2344) | — | Review |
| `ui.appBarReset` | edit | 1: [app_bar_reset_is_registered_and_only_requests_a_ui_reset](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2330) | — | Review |
| `ui.assistant` | edit | 1: [assistant_toggle_is_refused_headlessly_without_changing_the_document](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2355) | — | Review |
| `ui.dialog_ok` | edit | 1: [assistant_toggle_is_refused_headlessly_without_changing_the_document](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2355) | — | Review |
| `ui.palette` | edit | 1: [assistant_toggle_is_refused_headlessly_without_changing_the_document](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2355) | — | Review |
| `ui.toggle_visibility` | edit | 1: [assistant_toggle_is_refused_headlessly_without_changing_the_document](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2355) | — | Review |

## Document / integration

| SolidCraft command | Registry family | Upstream test bodies / example | CBPF source lead | Triage |
| --- | --- | --- | --- | --- |
| `annotation.choices` | annotation | 1: [a_components_standard_decides_what_a_frame_may_be](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L461) | — | Review |
| `annotation.datum.add` | annotation | 9: [model_datums_and_a_position_frame_attach_to_faces_by_name_save_reopen_and_undo_step_by_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L236) | — | Review |
| `annotation.datum.delete` | annotation | 3: [annotate_mode_finishes_as_one_undo_step_cancels_back_and_ends_for_another_edit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L288) | — | Review |
| `annotation.datum.edit` | annotation | — | — | Review |
| `annotation.datum.inspect` | annotation | — | — | Review |
| `annotation.frame.add` | annotation | 10: [model_datums_and_a_position_frame_attach_to_faces_by_name_save_reopen_and_undo_step_by_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L236) | — | Review |
| `annotation.frame.delete` | annotation | — | — | Review |
| `annotation.frame.edit` | annotation | 2: [annotation_check_lists_what_breaks_each_rule_with_its_fix_and_changes_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L362) | — | Review |
| `annotation.frame.inspect` | annotation | 2: [a_model_frame_whose_face_is_lost_is_kept_and_marked_lost_and_a_deleted_datum_leaves_it_needing_attention](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L330) | — | Review |
| `annotation.list` | annotation | 6: [model_datums_and_a_position_frame_attach_to_faces_by_name_save_reopen_and_undo_step_by_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L236) | — | Review |
| `annotation.plane.add` | annotation | 17: [model_datums_and_a_position_frame_attach_to_faces_by_name_save_reopen_and_undo_step_by_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L236) | — | Review |
| `annotation.plane.delete` | annotation | 1: [a_model_frame_whose_face_is_lost_is_kept_and_marked_lost_and_a_deleted_datum_leaves_it_needing_attention](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L330) | — | Review |
| `annotation.plane.edit` | annotation | — | — | Review |
| `annotation.plane.list` | annotation | — | — | Review |
| `annotation.standard` | annotation | 1: [a_components_standard_decides_what_a_frame_may_be](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L461) | — | Review |
| `assembly.bom` | bom | 74: [flat_counts_parts_through_subassemblies_and_top_counts_children](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L56) | — | Review |
| `assembly.bom.item.set` | bom | 3: [item_set_marks_duplicates_and_locks_and_a_renumber_keeps_locks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2105) | — | Review |
| `assembly.bom.renumber` | bom | 11: [a_new_rows_item_number_is_saved_in_the_changes_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2062) | — | Review |
| `bend_note.delete` | bend_notes | 2: [a_flat_view_writes_a_bend_note_along_its_bend_line](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L5597) | — | Review |
| `bend_note.list` | bend_notes | 2: [bend_notes_are_added_once_per_bend_and_read_their_text_from_the_bend](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L3881) | — | Review |
| `bend_note.place` | bend_notes | 1: [a_bend_note_moves_and_is_deleted_alone_and_is_kept_lost_when_its_bend_goes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L3910) | — | Review |
| `component.metadata` | bom | 16: [part_properties_survive_save_and_open_and_undo_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L100) | — | Review |
| `component.metadata.set` | bom | 59: [part_properties_survive_save_and_open_and_undo_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L100) | — | Review |
| `component.save_part` | split_files | — | — | Review |
| `component.split_all` | split_files | — | — | Review |
| `doc.open` | file | 104: [part_properties_survive_save_and_open_and_undo_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L100) | [embedded_connector.py:70](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/embedded_connector.py#L70) | Literal lead |
| `doc.recover` | file | 3: [recovering_a_design_saved_without_linked_bodies_reads_only_the_folders_allowed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L3128) | — | Review |
| `doc.recovery_discard` | file | — | — | Review |
| `doc.recovery_list` | file | — | — | Review |
| `document.activate` | documents | — | — | Review |
| `document.close` | documents | — | — | Review |
| `document.list` | documents | — | — | Review |
| `document.metadata` | metadata | 1: [a_part_number_follows_the_count_it_is_built_from](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L2402) | — | Review |
| `document.metadata.remove` | metadata | 1: [linked_part_properties_follow_the_design_and_keep_values_set_in_the_assembly](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L1363) | — | Review |
| `document.metadata.set` | metadata | 11: [inserted_design_carries_its_part_properties_into_the_bom](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L128) | — | Review |
| `drawing.auto_center_mark.exclude` | drawing_auto_mark | — | — | Review |
| `drawing.auto_center_mark.include` | drawing_auto_mark | — | — | Review |
| `drawing.auto_center_mark.inspect` | drawing_auto_mark | — | — | Review |
| `drawing.auto_center_mark.set` | drawing_auto_mark | 2: [centre_annotations_use_the_iso_chain_on_iso_sheets](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L28) | — | Review |
| `drawing.balloon.add` | drawing_balloon | 10: [a_parts_list_row_without_a_balloon_is_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L612) | — | Review |
| `drawing.balloon.delete` | drawing_balloon | 1: [a_balloon_and_a_note_are_deleted_by_their_own_commands](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L3009) | — | Review |
| `drawing.balloon.edit` | drawing_balloon | 2: [a_balloon_off_the_paper_is_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L637) | — | Review |
| `drawing.balloon.inspect` | drawing_balloon | 3: [the_open_assembly_sheet_follows_a_deleted_holder](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_table_tests.rs#L1038) | — | Review |
| `drawing.balloon.repair` | drawing_balloon | — | — | Review |
| `drawing.break.preview` | drawing_break | 3: [break_preview_is_read_only_and_reports_empty_gap_picks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs#L65) | — | Review |
| `drawing.center_line.add` | drawing_centre_line | 14: [a_centre_line_and_balloon_keep_their_groups_and_table_in_the_cached_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L901) | — | Review |
| `drawing.center_line.edit` | drawing_centre_line | 3: [a_centre_line_and_balloon_keep_their_groups_and_table_in_the_cached_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L901) | — | Review |
| `drawing.center_line.inspect` | drawing_centre_line | 8: [centre_line_commands_reject_coincident_points_and_support_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs#L182) | — | Review |
| `drawing.center_line.remove` | drawing_centre_line | 1: [centre_line_commands_reject_coincident_points_and_support_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs#L182) | — | Review |
| `drawing.center_mark.add` | drawing_centre_mark | 1: [posed_views_refuse_and_report_centre_annotations](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L4044) | — | Review |
| `drawing.center_mark.edit` | drawing_centre_mark | — | — | Review |
| `drawing.center_mark.inspect` | drawing_centre_mark | — | — | Review |
| `drawing.center_mark.remove` | drawing_centre_mark | — | — | Review |
| `drawing.check` | drawing_check | 14: [an_ordinate_set_keeps_off_the_view_beside_its_own](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L1349) | — | Review |
| `drawing.close` | drawing | 107: [inspect_says_where_a_balloon_stands_with_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L209) | [drawing.py:242](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L242) | Literal lead |
| `drawing.create` | drawing | 127: [a_balloon_on_an_exploded_view_ends_where_the_view_draws_its_edge](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L720) | [drawing.py:42](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L42) | Literal lead |
| `drawing.delete` | drawing | 6: [deleting_a_drawing_is_a_step_of_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1067) | — | Review |
| `drawing.dimension.add` | drawing_dimension | 21: [a_saved_break_can_be_inspected_cleared_and_undone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs#L6) | [drawing.py:181](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L181) | Literal lead |
| `drawing.dimension.edit` | drawing_dimension | 9: [dimensions_added_or_edited_on_broken_views_keep_their_anchors](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs#L215) | — | Review |
| `drawing.dimension.from_model` | drawing_model_dimensions | 1: [nothing_on_a_flat_pattern_view_points_at_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L4913) | — | Review |
| `drawing.dimension.inspect` | drawing_dimension | 20: [a_saved_break_can_be_inspected_cleared_and_undone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs#L6) | [drawing.py:185](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L185) | Literal lead |
| `drawing.dimension.repair` | drawing_dimension | 1: [the_milestone_plate_runs_the_m2_checkpoint_by_commands_alone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L1958) | — | Review |
| `drawing.export` | drawing_export | 18: [a_balloon_draws_on_its_sheet_with_its_number_and_its_leader](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L772) | [drawing.py:233](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L233) | Literal lead |
| `drawing.fill.delete` | drawing_fill | 1: [sheet_fill_commands_have_checked_schemas_and_hostile_requests_do_not_publish](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2357) | — | Review |
| `drawing.fill.edit` | drawing_fill | 2: [sheet_fills_keep_complete_holes_paper_units_and_drawing_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2194) | — | Review |
| `drawing.fill.inspect` | drawing_fill | 2: [sheet_fill_loss_retains_the_last_region_reopens_and_refuses_export_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2306) | — | Review |
| `drawing.fill.profiles` | drawing_fill | 4: [a_held_sheets_sketch_and_fill_are_out_of_date_by_their_kinds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L215) | — | Review |
| `drawing.gdt.choices` | drawing_gdt | — | — | Review |
| `drawing.gdt.datum.add` | drawing_gdt | — | — | Review |
| `drawing.gdt.datum.edit` | drawing_gdt | — | — | Review |
| `drawing.gdt.datum.inspect` | drawing_gdt | — | — | Review |
| `drawing.gdt.datum.remove` | drawing_gdt | — | — | Review |
| `drawing.gdt.frame.add` | drawing_gdt | — | — | Review |
| `drawing.gdt.frame.edit` | drawing_gdt | — | — | Review |
| `drawing.gdt.frame.inspect` | drawing_gdt | — | — | Review |
| `drawing.gdt.frame.remove` | drawing_gdt | — | — | Review |
| `drawing.gdt.standard` | drawing_gdt | 1: [asme_dimensions_use_unidirectional_horizontal_text_in_a_broken_line](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L4710) | — | Review |
| `drawing.hardware_callout.add` | drawing_hardware_callout | — | — | Review |
| `drawing.hole_callout` | hole_callout | — | — | Review |
| `drawing.image.add` | drawing_image | 3: [what_leaves_the_sheet_is_listed_one_sheet_at_a_time](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L706) | — | Review |
| `drawing.inspect` | drawing | 32: [a_list_can_show_only_what_its_sheet_balloons](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L407) | [drawing.py:208](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L208) | Literal lead |
| `drawing.list` | drawing | 3: [a_drawing_of_the_design_is_kept_in_it_and_opened](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L446) | — | Review |
| `drawing.note.add` | drawing_note | 27: [selection_delete_always_reports_both_centre_annotation_lists](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs#L68) | [drawing.py:197](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L197) | Literal lead |
| `drawing.note.delete` | drawing_note | 2: [an_svg_sheet_format_becomes_a_template](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_template_import_tests.rs#L36) | — | Review |
| `drawing.note.edit` | drawing_note | 4: [a_note_is_checked_where_its_alignment_puts_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L1326) | — | Review |
| `drawing.note.inspect` | drawing_note | 7: [copying_a_view_copies_its_mark_and_deleting_the_sheet_removes_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs#L148) | — | Review |
| `drawing.object.move` | drawing_object | — | — | Review |
| `drawing.open` | drawing | 101: [inspect_says_where_a_balloon_stands_with_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L209) | [drawing.py:217](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L217) | Literal lead |
| `drawing.open_file` | drawing_file | 2: [a_drawing_file_opens_on_the_design_it_draws_and_saves_back_to_its_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L5472) | — | Review |
| `drawing.pattern.delete` | drawing_fill | 2: [sheet_pattern_snapshots_preserve_duplicates_phase_units_and_references](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2281) | — | Review |
| `drawing.pattern.import` | drawing_fill | 6: [sheet_hatch_dots_are_eighty_real_disks_and_never_zero_length_strokes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2225) | — | Review |
| `drawing.pattern.inspect` | drawing_fill | 2: [sheet_pattern_snapshots_preserve_duplicates_phase_units_and_references](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2281) | — | Review |
| `drawing.print` | drawing_export | 2: [print_is_the_whole_drawings_pdf](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L2259) | — | Review |
| `drawing.properties` | drawing | 2: [model_and_drawing_commands_each_run_on_their_own_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L727) | — | Review |
| `drawing.properties.remove` | drawing | 2: [model_and_drawing_commands_each_run_on_their_own_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L727) | — | Review |
| `drawing.properties.set` | drawing | 5: [an_svg_sheet_format_becomes_a_template](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_template_import_tests.rs#L36) | [drawing.py:72](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L72) | Literal lead |
| `drawing.revise` | drawing_revision | — | — | Review |
| `drawing.revision.add` | drawing_revision | 7: [balloons_on_the_assembly_sheet_follow_the_model_and_its_revision_rows_stay](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L1019) | [drawing.py:81](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L81) | Literal lead |
| `drawing.revision.delete` | drawing_revision | 2: [balloons_on_the_assembly_sheet_follow_the_model_and_its_revision_rows_stay](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L1019) | — | Review |
| `drawing.revision.edit` | drawing_revision | — | — | Review |
| `drawing.revision.tag.add` | drawing_revision | 3: [the_assembly_sheet_keeps_its_parts_list_revisions_and_tag_through_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_table_tests.rs#L890) | — | Review |
| `drawing.revision.tag.delete` | drawing_revision | 1: [inspect_lists_everything_on_each_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L1441) | — | Review |
| `drawing.revision.tag.edit` | drawing_revision | — | — | Review |
| `drawing.save_file` | drawing_file | 2: [a_drawing_file_opens_on_the_design_it_draws_and_saves_back_to_its_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L5472) | — | Review |
| `drawing.scene` | drawing_scene | 34: [an_ordinate_sets_preview_keeps_off_the_view_beside_its_own_as_the_sheet_will](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L1375) | — | Review |
| `drawing.scene.hit` | drawing_scene | — | — | Review |
| `drawing.scene.line` | drawing_scene | — | — | Review |
| `drawing.set` | drawing | 46: [a_held_drawing_keeps_its_balloons_and_exports_them_from_a_scratch_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L948) | — | Review |
| `drawing.sheet.add` | drawing_sheet | 39: [balloons_go_with_their_view_when_it_is_copied_and_with_its_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L364) | — | Review |
| `drawing.sheet.delete` | drawing_sheet | 11: [balloons_go_with_their_view_when_it_is_copied_and_with_its_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L364) | — | Review |
| `drawing.sheet.reorder` | drawing_sheet | 1: [sheets_reorder_and_delete_but_one_always_stays](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_sheet_tests.rs#L187) | — | Review |
| `drawing.sheet.set` | drawing_sheet | 33: [overrides_and_suppressed_references_are_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L173) | [drawing.py:68](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L68) | Literal lead |
| `drawing.sketch.create` | drawing_sketch | 24: [a_held_sheets_sketch_and_fill_are_out_of_date_by_their_kinds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L215) | — | Review |
| `drawing.sketch.edit` | drawing_sketch | 17: [an_svg_sheet_format_becomes_a_template](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_template_import_tests.rs#L36) | — | Review |
| `drawing.sketch.fill` | drawing_fill | 11: [a_held_sheets_sketch_and_fill_are_out_of_date_by_their_kinds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L215) | — | Review |
| `drawing.sketch.inspect` | drawing_sketch | 10: [a_sheet_sketch_is_started_and_entered_only_with_the_drawing_focused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L2007) | — | Review |
| `drawing.status` | drawing_scene | 3: [the_plates_sheet_draws_what_the_model_has_and_the_same_after_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L3292) | — | Review |
| `drawing.symbol.define` | drawing_symbol | — | — | Review |
| `drawing.symbol.delete` | drawing_symbol | — | — | Review |
| `drawing.symbol.edit` | drawing_symbol | — | — | Review |
| `drawing.symbol.place` | drawing_symbol | 1: [a_lost_placement_and_its_unanswered_prompt_are_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L573) | — | Review |
| `drawing.symbol.placed.delete` | drawing_symbol | — | — | Review |
| `drawing.symbol.placed.edit` | drawing_symbol | — | — | Review |
| `drawing.symbol.placed.inspect` | drawing_symbol | — | — | Review |
| `drawing.table.add` | drawing_table | 10: [a_list_can_show_only_what_its_sheet_balloons](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L407) | — | Review |
| `drawing.table.delete` | drawing_table | 5: [a_balloon_reads_its_row_in_a_parts_list](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L519) | — | Review |
| `drawing.table.edit` | drawing_table | 2: [a_list_can_show_only_what_its_sheet_balloons](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L407) | — | Review |
| `drawing.table.inspect` | drawing_table | 1: [a_parts_list_counts_the_balloons_on_each_row](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L608) | — | Review |
| `drawing.template.apply` | drawing | 6: [a_logo_travels_in_a_template_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs#L292) | — | Review |
| `drawing.template.import` | drawing_template_import | — | — | Review |
| `drawing.template.list` | drawing | 1: [a_drawing_starts_from_a_template](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L78) | — | Review |
| `drawing.template.save` | drawing | 6: [a_logo_travels_in_a_template_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs#L292) | — | Review |
| `drawing.title_block.logo` | drawing_image | — | — | Review |
| `drawing.update` | drawing_scene | 12: [a_held_drawing_keeps_its_balloons_and_exports_them_from_a_scratch_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L948) | — | Review |
| `drawing.view.auxiliary` | drawing_view | — | — | Review |
| `drawing.view.base` | drawing_view | 35: [a_balloon_on_an_exploded_view_ends_where_the_view_draws_its_edge](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L720) | — | Review |
| `drawing.view.break` | drawing_break | 3: [overlays_and_breaks_are_refused_atomically_in_both_editing_orders](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs#L144) | — | Review |
| `drawing.view.copy_to_sheet` | drawing_view | 9: [balloons_go_with_their_view_when_it_is_copied_and_with_its_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L364) | — | Review |
| `drawing.view.detail` | drawing_view | 1: [a_detail_view_and_a_turned_view_are_kept_apart](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L6745) | — | Review |
| `drawing.view.edit` | drawing_view | 57: [a_balloon_is_refused_on_a_part_its_view_leaves_out](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L144) | [drawing.py:112](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L112) | Literal lead |
| `drawing.view.flat` | drawing_view | 1: [a_cut_away_copy_loses_only_its_own_callout](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_hardware_callout_tests.rs#L117) | — | Review |
| `drawing.view.inspect` | drawing_view | 10: [balloons_go_with_their_view_when_it_is_copied_and_with_its_sheet](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L364) | [drawing.py:145](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L145) | Literal lead |
| `drawing.view.move` | drawing_view | 2: [overlapping_views_after_a_model_edit_are_listed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L387) | — | Review |
| `drawing.view.move_to_sheet` | drawing_view | 2: [a_sheet_with_views_on_it_goes_only_with_them](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_sheet_tests.rs#L216) | — | Review |
| `drawing.view.projected` | drawing_view | 4: [a_balloon_is_refused_on_a_part_its_view_leaves_out](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs#L144) | — | Review |
| `drawing.view.projection_for` | drawing_view | — | — | Review |
| `drawing.view.section` | drawing_view | 12: [a_pocket_depth_can_be_placed_on_a_full_section](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs#L2145) | — | Review |
| `drawing.view.snapshot` | drawing_view | 1: [a_reference_part_much_bigger_than_the_model_is_held_or_refused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L2217) | — | Review |
| `drawing.view.standard` | drawing_view | 1: [a_thin_section_across_a_spline_round_fills_and_exports](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L843) | [drawing.py:98](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/drawing.py#L98) | Literal lead |
| `file.apps` | file | — | — | Review |
| `file.copy` | file_library | 4: [copy_refuses_to_close_a_link_cycle_without_creating_the_destination](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L4270) | — | Review |
| `file.export` | file | 43: [a_mesh_body_in_the_sockets_way_keeps_it_from_being_reported_clear](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L975) | [backend.py:452](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/backend.py#L452) | Literal lead |
| `file.export_3mf` | file | — | — | Review |
| `file.export_mjcf` | file | 7: [mjcf_command_writes_the_meshes_then_the_model](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mjcf_tests.rs#L468) | — | Review |
| `file.export_obj` | file | — | — | Review |
| `file.export_sdf` | file | 6: [a_design_without_linked_designs_is_written_as_it_always_was](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/robot_links_tests.rs#L431) | — | Review |
| `file.export_step` | file | 13: [a_signed_designs_export_names_the_signed_save_it_came_from](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs#L2551) | — | Review |
| `file.export_stl` | file | 6: [an_inserted_mesh_is_cut_where_it_is_placed](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mesh_tests.rs#L523) | — | Review |
| `file.export_urdf` | file | 14: [a_two_level_linked_design_comes_out_as_links_and_joints_named_behind_their_placement_path](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/robot_links_tests.rs#L155) | — | Review |
| `file.export_urdf_options` | file | 1: [the_options_command_exports_as_export_urdf_does](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/urdf_tests.rs#L1730) | — | Review |
| `file.export_view_dxf` | view_dxf | 1: [the_meshs_chord_follows_the_scale](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L1704) | — | Review |
| `file.gpg_keys` | file | — | — | Review |
| `file.import_cache_clear` | file | — | — | Review |
| `file.insert_mesh` | file | 20: [a_static_material_names_a_phantoms_own_row_and_a_mesh_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1324) | — | Review |
| `file.insert_step` | file | 26: [a_part_and_its_step_round_trips_are_identical](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_tests.rs#L186) | — | Review |
| `file.locks` | file_locks | — | — | Review |
| `file.move` | file_library | 4: [move_refuses_to_close_a_link_cycle_without_removing_the_source](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L4265) | — | Review |
| `file.new` | file | 21: [user_defined_material_survives_save_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L876) | [embedded_connector.py:70](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/embedded_connector.py#L70) | Literal lead |
| `file.open_in_easyprint` | file | — | — | Review |
| `file.package` | file | — | — | Review |
| `file.revert_saved` | file | — | — | Review |
| `file.save` | file | 149: [inserted_design_carries_its_part_properties_into_the_bom](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L128) | — | Review |
| `file.save_all` | file | — | — | Review |
| `file.save_as` | file | 36: [part_properties_survive_save_and_open_and_undo_in_one_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L100) | — | Review |
| `file.save_mesh` | file | — | — | Review |
| `file.send_to_app` | file | — | — | Review |
| `file.send_to_slicer` | file | — | — | Review |
| `file.slicers` | file | — | — | Review |
| `file.stl_to_step` | file | — | — | Review |
| `file.trash` | file_library | — | — | Review |
| `file.verify` | file | — | — | Review |
| `file.verify_export` | export_stamp | — | — | Review |
| `generator.check` | generator | — | — | Review |
| `generator.code` | generator | — | — | Review |
| `generator.insert` | generator | — | — | Review |
| `generator.list` | generator | — | — | Review |
| `generator.parse` | generator | — | — | Review |
| `generator.template` | generator | — | — | Review |
| `library.apply` | libraries | 4: [catalog_explicit_material_rename_and_identical_definition_reuse](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/libraries_tests.rs#L221) | — | Review |
| `library.export` | libraries | 4: [catalog_export_obeys_file_scope_in_new_file_and_overwrite_modes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/libraries_tests.rs#L108) | — | Review |
| `library.inspect` | libraries | 1: [catalog_inspection_export_and_no_clobber_do_not_touch_design_or_history](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/libraries_tests.rs#L240) | — | Review |
| `material.create` | materials | 10: [a_row_names_the_material_its_mass_is_worked_out_with](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1568) | [presentation.py:157](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L157) | Literal lead |
| `material.delete` | materials | 3: [user_defined_material_is_edited_renamed_and_deleted](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L801) | — | Review |
| `material.edit` | materials | 4: [user_defined_material_is_edited_renamed_and_deleted](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L801) | — | Review |
| `material.inspect` | materials | — | [presentation.py:178](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L178) | Literal lead |
| `material.properties.directional` | material_properties | — | — | Review |
| `material.properties.validate` | material_properties | — | — | Review |
| `note.add` | notes | — | — | Review |
| `note.delete` | notes | — | — | Review |
| `note.list` | notes | — | — | Review |
| `note.update` | notes | — | — | Review |
| `occurrence.bom_type` | bom | 10: [a_purchased_occurrence_of_a_kit_part_is_listed_without_its_kit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L994) | — | Review |
| `sheet.bend_notes.add` | bend_notes | 4: [a_flat_view_writes_a_bend_note_along_its_bend_line](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L5597) | — | Review |
| `sketch.drawing_bounds` | sketch_import | — | — | Review |
| `sketch.export_dxf` | sketch_import | — | — | Review |
| `sketch.export_svg` | sketch_import | — | — | Review |
| `sketch.insert_airfoil` | sketch_import | — | — | Review |
| `sketch.insert_dxf` | sketch_import | 8: [planar_sheet_intersection_retains_exact_outline_and_islands](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L232) | — | Review |
| `sketch.insert_svg` | sketch_import | 7: [a_fillet_rounds_a_corner_of_two_conics](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_corner_tests.rs#L836) | — | Review |

## Inspection / verification

| SolidCraft command | Registry family | Upstream test bodies / example | CBPF source lead | Triage |
| --- | --- | --- | --- | --- |
| `annotation.check` | annotation_check | 2: [annotation_check_lists_what_breaks_each_rule_with_its_fix_and_changes_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L362) | — | Review |
| `appearance.assign` | inspect | 40: [clone_preserves_physical_material_and_independent_styles](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L101) | [presentation.py:75](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L75) | Literal lead |
| `appearance.chain` | inspect | 5: [a_board_with_four_holes_has_the_volume_of_the_board_less_the_holes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L72) | — | Review |
| `appearance.copy` | inspect | — | — | Review |
| `appearance.favorite` | inspect | — | — | Review |
| `appearance.library` | inspect | — | — | Review |
| `appearance.list` | inspect | — | — | Review |
| `appearance.paste` | inspect | — | — | Review |
| `appearance.replace` | inspect | 1: [ambiguous_component_names_are_refused_without_changing_the_session](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L219) | — | Review |
| `assembly.mass_properties` | mass_properties | 22: [a_subassembly_weighs_what_it_holds_in_each_of_its_occurrences](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L1173) | — | Review |
| `assembly.propagate` | where_used | 9: [a_root_that_is_not_a_folder_is_refused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/where_used_tests.rs#L167) | — | Review |
| `assembly.stability` | assembly_stability | — | — | Review |
| `diagnostics.crash_report` | diagnostics | — | — | Review |
| `diagnostics.crash_reports` | diagnostics | — | — | Review |
| `diagnostics.crash_reports.clear` | diagnostics | — | — | Review |
| `diagnostics.crash_test` | diagnostics | — | — | Review |
| `diagnostics.profile` | diagnostics | — | — | Review |
| `diagnostics.report_issue` | diagnostics | — | — | Review |
| `diagnostics.report_issue_status` | diagnostics | — | — | Review |
| `diagnostics.validation` | diagnostics | — | — | Review |
| `doc.info` | inspect | — | — | Review |
| `document.inspect` | inspect | 9: [perforated_sheet_properties_include_holes_and_their_off_centre_volume_moment](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L196) | [executors/context.py:92](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/context.py#L92) | Literal lead |
| `document.revision` | inspect | — | — | Review |
| `engine.commands` | inspect | 1: [model_and_drawing_commands_each_run_on_their_own_part](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs#L727) | — | Review |
| `engine.describe` | inspect | 3: [history_playback_is_a_typed_display_request_without_history_edits](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L150) | — | Review |
| `inspect.center_of_mass` | sketch_inspect | 3: [a_component_extruded_from_another_components_face_moves_independently](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/face_tests.rs#L112) | — | Review |
| `inspect.classify_points` | inspect | 3: [linked_subassembly_with_rotated_part_detects_rib_overlap_and_touching_face](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L747) | — | Review |
| `inspect.clearance` | clearance | 43: [an_overlap_of_one_cubic_millimetre_is_reported](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L38) | — | Review |
| `inspect.colored_components` | inspect | — | — | Review |
| `inspect.compare` | compare | 12: [a_box_and_its_copy_are_identical](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_tests.rs#L37) | — | Review |
| `inspect.compare_picture` | compare_picture | 18: [a_matching_picture_scores_high_with_flat_edges](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_picture_tests.rs#L102) | — | Review |
| `inspect.curvature_comb` | sketch_inspect | — | — | Review |
| `inspect.face_kernel_info` | inspect | — | — | Review |
| `inspect.fastener_rationalize` | fastener_rationalize | — | — | Review |
| `inspect.hole_stacks` | hole_stacks | — | — | Review |
| `inspect.holes` | holes | 1: [a_null_hole_direction_goes_back_to_the_faces_normal_in_one_undoable_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L4670) | — | Review |
| `inspect.isocurve` | sketch_inspect | — | — | Review |
| `inspect.machinability` | machinability | — | — | Review |
| `inspect.measure` | inspect | 131: [a_linked_subassembly_keeps_the_names_of_its_components_bodies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2803) | [embedded_connector.py:62](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/embedded_connector.py#L62) | Literal lead |
| `inspect.minimum_radius` | sketch_inspect | 2: [engraving_a_long_channel_keeps_its_corner_rounds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L7158) | — | Review |
| `inspect.parameter_sweep` | parameter_sweep | — | — | Review |
| `inspect.parameter_variants` | parameter_sweep | — | — | Review |
| `inspect.section` | section | 1: [view_dxf_exports_the_view_as_the_section_cuts_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/view_dxf_tests.rs#L964) | — | Review |
| `inspect.section.delete` | section | — | — | Review |
| `inspect.section.list` | section | — | — | Review |
| `inspect.section.rename` | section | — | — | Review |
| `inspect.section.save` | section | — | — | Review |
| `inspect.section.show` | section | — | — | Review |
| `inspect.silhouette` | silhouette | — | — | Review |
| `inspect.socket_reach` | socket_reach | 2: [a_socket_is_blocked_by_a_rib_in_its_path_and_not_by_a_wall_beside_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L925) | — | Review |
| `inspect.surface_types` | inspect | — | — | Review |
| `inspect.sweep_clearance` | sweep_clearance | — | — | Review |
| `inspect.tolerance_stack` | tolerance_stack | — | — | Review |
| `inspect.where_used` | where_used | 6: [where_used_lists_direct_and_transitive_parents_children_first](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/where_used_tests.rs#L84) | — | Review |
| `material.assign` | inspect | 55: [a_static_material_stands_for_its_part_in_what_an_assembly_shares](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L1353) | [presentation.py:67](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L67) | Literal lead |
| `material.list` | inspect | 1: [user_defined_material_is_edited_renamed_and_deleted](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L801) | [presentation.py:164](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L164) | Literal lead |
| `model.body_features` | inspect | — | — | Review |
| `model.edges` | inspect | 2: [an_edge_named_without_a_point_is_marked_at_a_point_on_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L142) | [executors/topology.py:150](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/topology.py#L150) | Literal lead |
| `model.faces` | inspect | 19: [legacy_hole_names_keep_their_numbering_until_a_point_is_lost](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L95) | [executors/solid.py:448](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/solid.py#L448) | Literal lead |
| `model.threads` | inspect | 3: [separate_body_pattern_copies_tapped_hole_markings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5209) | — | Review |
| `sketch.inspect` | inspect | 59: [renaming_a_plane_keeps_its_projections_canvases_and_hidden_state](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L1868) | [executors/sketch.py:235](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/sketch.py#L235) | Literal lead |

## Specialist / scope review

| SolidCraft command | Registry family | Upstream test bodies / example | CBPF source lead | Triage |
| --- | --- | --- | --- | --- |
| `body.print_face` | print_face | 2: [a_dome_keeps_other_flat_faces_attachable_for_print_face_and_sketch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L6366) | — | Review |
| `body.print_faces` | print_face | 1: [a_dome_keeps_other_flat_faces_attachable_for_print_face_and_sketch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L6366) | — | Review |
| `contact.check` | motion | 8: [initially_overlapping_assembly_can_move_out_for_recovery](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs#L212) | — | Review |
| `contact.create` | motion | 23: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | — | Review |
| `contact.disable_all` | motion | 4: [slider_cannot_tunnel_to_a_collision_free_endpoint](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs#L59) | — | Review |
| `contact.edit` | motion | 5: [deleted_motion_item_ids_are_not_reused_after_reopening](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L30) | — | Review |
| `contact.enable_all` | motion | 1: [contact_sets_stop_a_driven_joint_at_touching](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L606) | — | Review |
| `contact.enable_sets` | motion | 11: [initially_overlapping_assembly_can_move_out_for_recovery](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs#L212) | — | Review |
| `contact.list` | motion | — | — | Review |
| `explode.create` | motion | 27: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | [presentation.py:110](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L110) | Literal lead |
| `explode.delete` | motion | 5: [a_deleted_exploded_view_leaves_the_views_that_named_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L3126) | — | Review |
| `explode.list` | motion | 1: [exploded_views_show_without_changing_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L1002) | — | Review |
| `explode.show` | motion | 13: [a_shown_exploded_entry_follows_a_part_a_joint_solve_moves](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L960) | [presentation.py:144](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/presentation.py#L144) | Literal lead |
| `file.gerber_files` | board_import | 2: [a_boards_folder_is_inserted_as_one_set](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L185) | — | Review |
| `file.insert_gerber` | board_import | 10: [inserting_a_board_from_its_files_is_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs#L127) | — | Review |
| `form.blend.export` | forms_prototype | — | — | Review |
| `form.blend.import` | forms_prototype | — | — | Review |
| `form.edit` | forms_prototype | — | — | Review |
| `form.pipe` | forms_prototype | — | — | Review |
| `form.prototype.close` | forms_prototype | — | — | Review |
| `form.prototype.commit` | forms_prototype | 2: [a_form_pattern_requires_its_source_before_the_insertion_marker](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L452) | — | Review |
| `form.prototype.create` | forms_prototype | 4: [assemble_mode_blocks_geometry_commands_until_it_is_finished](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L99) | — | Review |
| `form.prototype.extrude_drag` | forms_prototype | — | — | Review |
| `form.prototype.finish_options` | forms_prototype | — | — | Review |
| `form.prototype.insert_edge` | forms_prototype | — | — | Review |
| `form.prototype.insert_loop` | forms_prototype | — | — | Review |
| `form.prototype.insert_points` | forms_prototype | — | — | Review |
| `form.prototype.inspect` | forms_prototype | — | — | Review |
| `form.prototype.make_symmetric` | forms_prototype | — | — | Review |
| `form.prototype.match` | forms_prototype | — | — | Review |
| `form.prototype.parameters` | forms_prototype | — | — | Review |
| `form.prototype.project` | forms_prototype | — | — | Review |
| `form.prototype.quality` | forms_prototype | — | — | Review |
| `form.prototype.redo` | forms_prototype | — | — | Review |
| `form.prototype.refine` | forms_prototype | — | — | Review |
| `form.prototype.set_surface_vertices` | forms_prototype | — | — | Review |
| `form.prototype.set_vertices` | forms_prototype | — | — | Review |
| `form.prototype.symmetry` | forms_prototype | — | — | Review |
| `form.prototype.tool.apply` | forms_prototype | — | — | Review |
| `form.prototype.tool.begin` | forms_prototype | — | — | Review |
| `form.prototype.tool.cancel` | forms_prototype | — | — | Review |
| `form.prototype.tool.preview` | forms_prototype | — | — | Review |
| `form.prototype.topology` | forms_prototype | — | — | Review |
| `form.prototype.transform` | forms_prototype | — | — | Review |
| `form.prototype.undo` | forms_prototype | — | — | Review |
| `form.prototype.unweld` | forms_prototype | — | — | Review |
| `form.prototype.validate` | forms_prototype | — | — | Review |
| `form.prototype.weld` | forms_prototype | — | — | Review |
| `form.refined_weld` | forms_prototype | — | — | Review |
| `form.refined_weld.remove` | forms_prototype | — | — | Review |
| `form.repair` | forms_prototype | — | — | Review |
| `form.surface` | forms_prototype | — | — | Review |
| `frame.cope` | frame | 14: [cope_retains_rename_edit_undo_and_design_cache_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L10005) | — | Review |
| `frame.end_cap` | frame_end_cap | 29: [an_end_cap_on_the_third_member_fitted_at_a_point_is_refused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L946) | — | Review |
| `frame.end_plate` | frame_end_plate | 17: [end_plate_on_both_tube_ends_defaults_to_section_plus_twenty](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L11768) | — | Review |
| `frame.end_plate.inspect` | frame_end_plate | 4: [end_plate_inspect_lists_the_free_ends_that_fit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L11849) | — | Review |
| `frame.export_cope_dxf` | frame | 10: [cope_retains_rename_edit_undo_and_design_cache_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L10005) | — | Review |
| `frame.gusset` | frame_gusset | 5: [a_trimmed_member_keeps_its_gusset_identity_after_cached_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L9163) | — | Review |
| `frame.member` | frame | 259: [members_follow_every_line_of_a_rectangle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L231) | — | Review |
| `frame.multi_trim` | frame | 9: [multi_trim_sets_a_corner](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L5902) | — | Review |
| `frame.plate` | frame | 13: [mounting_plates_are_centred_on_hollow_member_ends_and_leave_the_member_alone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L10747) | — | Review |
| `frame.profile.insert` | frame | 6: [bad_profiles_are_refused_with_the_reason](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L73) | — | Review |
| `frame.profile.list` | frame | 2: [list_gives_every_kind_with_a_working_example](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L43) | — | Review |
| `frame.profile.properties` | frame | 7: [list_gives_every_kind_with_a_working_example](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L43) | — | Review |
| `frame.remove_member` | frame | 1: [remove_member_refuses](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L2274) | — | Review |
| `frame.rotate_member` | frame_rotate_member | 32: [a_later_end_fits_to_an_earlier_member_turned_by_a_rotate_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L5101) | — | Review |
| `frame.trim` | frame | 36: [a_side_given_must_face_the_member](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L7945) | — | Review |
| `gear.edit` | gears | — | — | Review |
| `gear.insert` | gears | — | — | Review |
| `inspect.accessibility` | surface_analysis | — | — | Review |
| `inspect.analysis` | surface_analysis | — | — | Review |
| `inspect.continuity` | surface_analysis | 2: [a_loft_end_above_g0_on_a_face_follows_square_and_drafted_walls](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L7317) | — | Review |
| `inspect.control_net` | control_net | — | — | Review |
| `inspect.control_net_check` | control_net | — | — | Review |
| `inspect.curvature_map` | surface_analysis | — | — | Review |
| `inspect.draft` | surface_analysis | — | — | Review |
| `inspect.environment_map` | surface_analysis | — | — | Review |
| `inspect.overhang` | surface_analysis | — | — | Review |
| `inspect.overhang.report` | surface_analysis | — | — | Review |
| `inspect.thickness` | surface_analysis | — | — | Review |
| `inspect.zebra` | surface_analysis | — | — | Review |
| `joint.find_limits` | motion | 7: [find_limits_meets_the_block_both_ways_round](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_sweep_tests.rs#L467) | — | Review |
| `joint.sweep` | motion | 16: [a_door_swings_until_it_meets_the_block](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_sweep_tests.rs#L49) | — | Review |
| `mesh.convert` | mesh | 2: [a_converted_meshs_face_extrudes_on_a_fixed_plane_when_asked](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L5698) | — | Review |
| `mesh.reduce` | mesh | — | — | Review |
| `mesh.section_stack` | mesh | 22: [a_box_mesh_gets_one_rectangle_sketch_on_each_plane](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mesh_tests.rs#L238) | — | Review |
| `model.control_net` | control_net | — | — | Review |
| `motion.delete` | motion | 7: [a_study_step_past_the_end_draws_the_last_and_a_gone_study_is_said](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs#L3660) | — | Review |
| `motion.export` | motion | 11: [motion_play_and_sparse_export_share_swept_contact_checks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs#L134) | — | Review |
| `motion.export_animation` | motion | 2: [an_animation_has_the_frames_and_the_size_asked_for](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L1169) | — | Review |
| `motion.interference` | motion | 11: [interference_names_the_step_two_parts_start_to_collide](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_analysis_tests.rs#L142) | — | Review |
| `motion.list` | motion | 13: [associative_trace_follows_a_study_and_survives_serialization](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3655) | — | Review |
| `motion.load_case` | motion_simulate::load_case | 8: [an_arm_turning_uniformly_has_a_centripetal_cut](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_load_case_tests.rs#L358) | — | Review |
| `motion.play` | motion | 37: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | — | Review |
| `motion.plot` | motion | 11: [four_bar_rocker_velocity_matches_its_analytic_derivative](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_analysis_tests.rs#L25) | — | Review |
| `motion.simulate` | motion_simulate | 35: [a_block_pushed_into_a_rigid_stop_arrives_with_the_speed_of_a_uniform_acceleration](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_limits_tests.rs#L153) | — | Review |
| `motion.study` | motion | 77: [paste_new_internal_motion_study_drives_only_the_copied_assembly_and_reopens](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs#L324) | — | Review |
| `motion.trace` | motion | 11: [four_bar_coupler_point_traces_its_closed_form_curve](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3504) | — | Review |
| `motion.trace.edit` | motion | 2: [associative_trace_reuses_pose_and_unrelated_edits_but_follows_drive_expressions](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3584) | — | Review |
| `motion.trace.keep` | motion | 12: [associative_trace_reuses_pose_and_unrelated_edits_but_follows_drive_expressions](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3584) | — | Review |
| `parts.fastener` | parts | 1: [insert_reads_the_scene_once_for_all_the_holes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parts_hole_scene_tests.rs#L212) | — | Review |
| `parts.insert` | parts | 6: [standard_parts_carry_a_part_number_that_follows_a_resize](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L350) | — | Review |
| `parts.library` | parts | — | — | Review |
| `parts.resize` | parts | 3: [standard_parts_carry_a_part_number_that_follows_a_resize](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs#L350) | — | Review |
| `parts.seats` | parts | — | — | Review |
| `pointcloud.delete` | point_cloud | — | — | Review |
| `pointcloud.deviation` | point_cloud_deviation | — | — | Review |
| `pointcloud.edit` | point_cloud | — | — | Review |
| `pointcloud.insert` | point_cloud | — | — | Review |
| `pointcloud.list` | point_cloud | — | — | Review |
| `pointcloud.reload` | point_cloud | — | — | Review |
| `pulley.insert` | pulleys | 4: [a_flanged_pulley_with_a_bore_has_the_volume_worked_out_by_hand](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/pulleys_tests.rs#L80) | — | Review |
| `render.aging.describe` | render | — | — | Review |
| `render.backends` | render | — | — | Review |
| `render.camera.fit` | render | 2: [registered_product_camera_fit_changes_only_view_and_keeps_orientation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1517) | — | Review |
| `render.camera.get` | render | 2: [registered_product_camera_fit_changes_only_view_and_keeps_orientation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1517) | — | Review |
| `render.camera.set` | render | 3: [registered_product_camera_fit_changes_only_view_and_keeps_orientation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1517) | — | Review |
| `render.cancel` | render | 12: [runtime_commands_preserve_document_history_and_evaluation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L571) | — | Review |
| `render.coat.bind` | render | 2: [saved_coat_cpu_direct_and_path_render_match_independent_normal_incidence_layer_and_zero_is_exact](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L2631) | — | Review |
| `render.coat.unbind` | render | — | — | Review |
| `render.effects.describe` | render | — | — | Review |
| `render.environment.set` | render | 4: [environment_editor_rotation_wraps_and_each_edit_is_one_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L70) | — | Review |
| `render.export` | render | 10: [saved_cpu_progressive_check_start_and_export_preserve_the_exact_final](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L723) | — | Review |
| `render.hdr.inspect` | render | 6: [saved_gpu_job_routes_before_dispatch_and_reaches_preflight_and_start_without_hardware](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L103) | — | Review |
| `render.library.appearance.apply` | render | 1: [uniform_appearance_requires_acknowledged_projection_and_preserves_physical_data](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L378) | — | Review |
| `render.library.describe` | render | 1: [authored_library_search_is_bounded_and_concepts_are_not_runtime_presets](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L10) | — | Review |
| `render.library.environment.apply` | render | 4: [builtin_hdr_capture_is_atomic_undoable_deduplicated_and_path_independent](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L218) | — | Review |
| `render.library.list` | render | 3: [authored_library_search_is_bounded_and_concepts_are_not_runtime_presets](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L10) | — | Review |
| `render.library.physical.prepare` | render | — | — | Review |
| `render.library.preview` | render | 1: [resource_availability_and_original_previews_are_bounded_and_nonmutating](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L136) | — | Review |
| `render.library.studio.apply` | render | 6: [complete_authored_rig_keeps_passive_cards_nonemissive_and_scales_exactly_once](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L581) | — | Review |
| `render.library.studio.prepare` | render | 5: [studio_adapter_does_not_invent_passive_cards_calibration_or_extra_suns](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L398) | — | Review |
| `render.library.surface.bind` | render | 11: [cpu_saved_surface_preflight_and_real_factory_render_captured_builtins_after_reopen_without_mutation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L2262) | — | Review |
| `render.library.surface.prepare` | render | 2: [explicit_surface_prepare_has_physical_scale_and_does_not_assign_materials](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L265) | — | Review |
| `render.library.surface.unbind` | render | 3: [imported_wood_maps_reopen_without_source_and_keep_geometry_history_and_resource_users](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L76) | — | Review |
| `render.library.targets` | render | 6: [runtime_checked_hdr_keeps_two_stable_glass_targets_and_exact_cpu_options_without_saving_the_draft](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L2429) | — | Review |
| `render.lights.add` | render | 12: [render_lights_edit_commands_publish_one_undo_and_preserve_other_settings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L276) | — | Review |
| `render.lights.duplicate` | render | 6: [render_lights_edit_commands_publish_one_undo_and_preserve_other_settings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L276) | — | Review |
| `render.lights.list` | render | 8: [render_lights_edit_commands_publish_one_undo_and_preserve_other_settings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L276) | — | Review |
| `render.lights.remove` | render | 5: [render_lights_edit_commands_publish_one_undo_and_preserve_other_settings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L276) | — | Review |
| `render.lights.set` | render | 9: [render_lights_small_area_pose_and_resize_preserve_aspect_and_emitting_side](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L243) | — | Review |
| `render.optics.bind` | render | 11: [saved_cpu_optics_match_runtime_capture_pixels_prefixes_cancel_and_accounting](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1818) | — | Review |
| `render.optics.unbind` | render | — | — | Review |
| `render.preflight` | render | 62: [saved_raster_jobs_and_legacy_requests_share_output_without_runtime_overrides](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L59) | — | Review |
| `render.preset.apply` | render | 4: [native_studios_resolve_without_mutation_and_apply_one_complete_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L16) | — | Review |
| `render.preset.resolve` | render | 3: [native_studios_resolve_without_mutation_and_apply_one_complete_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L16) | — | Review |
| `render.quality.prepare` | render | 3: [quality_projection_never_claims_adaptive_or_unbounded_profiles](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L116) | — | Review |
| `render.result.copy` | render | 1: [output_viewer_copy_validates_completed_job_without_mutation_or_pixel_payloads](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1619) | — | Review |
| `render.result.pin` | render | — | — | Review |
| `render.result.regrade` | render | 2: [saved_cpu_output_runs_exports_and_regrades_its_exact_retained_native_master](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L764) | — | Review |
| `render.scene` | render | 26: [saved_cpu_job_reopens_and_supplies_exact_options_and_one_exposure_to_check_and_start](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L313) | — | Review |
| `render.settings.apply` | render | — | — | Review |
| `render.settings.capture_hdr` | render | 5: [saved_gpu_job_routes_before_dispatch_and_reaches_preflight_and_start_without_hardware](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L103) | — | Review |
| `render.settings.get` | render | 4: [portable_job_save_is_host_independent_atomic_and_undoable_without_geometry_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L725) | — | Review |
| `render.settings.set` | render | 40: [saved_raster_jobs_and_legacy_requests_share_output_without_runtime_overrides](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L59) | — | Review |
| `render.shot.duplicate` | render | 1: [saved_shot_commands_preserve_exact_resources_reject_collisions_and_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L88) | — | Review |
| `render.shot.remove` | render | 1: [saved_shot_commands_preserve_exact_resources_reject_collisions_and_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L88) | — | Review |
| `render.shot.rename` | render | 1: [saved_shot_commands_preserve_exact_resources_reject_collisions_and_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L88) | — | Review |
| `render.stage.backdrop` | render | 1: [physical_backgrounds_preserve_geometry_lights_camera_and_one_undo](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs#L159) | — | Review |
| `render.stage.clear` | render | 1: [saved_passive_ground_keeps_cad_unchanged_and_is_revalidated_after_product_motion](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L548) | — | Review |
| `render.stage.ground` | render | 4: [cpu_stage_preflight_describes_actual_opt_in_path_transport_without_changing_the_physical_stage](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L2112) | — | Review |
| `render.start` | render | 64: [saved_raster_jobs_and_legacy_requests_share_output_without_runtime_overrides](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L59) | — | Review |
| `render.status` | render | 17: [saved_raster_jobs_and_legacy_requests_share_output_without_runtime_overrides](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L59) | — | Review |
| `render.surface.import` | render | 3: [imported_wood_maps_reopen_without_source_and_keep_geometry_history_and_resource_users](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L76) | — | Review |
| `render.texture.list` | render | 1: [imported_wood_maps_reopen_without_source_and_keep_geometry_history_and_resource_users](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L76) | — | Review |
| `render.texture.remove` | render | 1: [imported_wood_maps_reopen_without_source_and_keep_geometry_history_and_resource_users](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs#L76) | — | Review |
| `route.accept` | motion | 3: [an_acceptance_anchors_nearby_and_yields_to_the_geometry_far_away](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L5129) | — | Review |
| `route.body` | motion | 8: [solved_interference_follows_the_branch_the_motion_arrived_on](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L4928) | — | Review |
| `route.check` | motion | 40: [a_turret_on_a_floating_pedestal_says_it_moves_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3091) | — | Review |
| `route.create` | motion | 31: [a_route_anchor_refuses_replacement_through_an_unchanged_link_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L92) | — | Review |
| `route.delete` | motion | 4: [a_turret_on_a_floating_pedestal_says_it_moves_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3091) | — | Review |
| `route.edit` | motion | 10: [a_turret_on_a_floating_pedestal_says_it_moves_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs#L3091) | — | Review |
| `route.list` | motion | 14: [a_route_anchor_refuses_replacement_through_an_unchanged_link_file](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L92) | — | Review |
| `scan.align` | scan_align | — | — | Review |
| `shaft_spline.insert` | shaft_spline | — | — | Review |
| `sketch.arc3d` | sketch_3d | 19: [two_compound_spatial_bends_carry_a_rectangular_section_without_restarting_its_up_direction](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L9447) | — | Review |
| `sketch.blend_curve3d` | sketch_3d | — | — | Review |
| `sketch.constraint.along_axis` | sketch_3d | 15: [a_3d_sketch_with_dimensions_and_constraints_replays](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/script_tests.rs#L609) | — | Review |
| `sketch.constraint.on_plane` | sketch_3d | 11: [relations_3d_square_up_a_frame_corner_and_hold_it_to_the_origin_planes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L1845) | — | Review |
| `sketch.create3d` | sketch_3d | 7: [create3d_starts_a_3d_sketch_with_no_plane_in_one_undo_step](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L463) | — | Review |
| `sketch.line3d` | sketch_3d | 108: [sweep_join_refuses_a_sketch_face_body_whose_placement_is_hidden](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L3419) | — | Review |
| `sketch.move3d` | sketch_3d | 33: [cope_follows_stock_parameters_and_checks_real_container_roundtrip](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L10100) | — | Review |
| `sketch.point3d` | sketch_3d | 29: [wire_frame_second_occurrence_world_inputs_move_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L32) | — | Review |
| `sketch.spline3d` | sketch_3d | 15: [a_nearly_straight_spline_is_not_accepted_as_straight_tube_stock](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L9484) | — | Review |
| `sketch.spline3d.control_point` | sketch_3d | 1: [including_projecting_and_intersecting_3d_sketch_wires_keeps_exact_geometry](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L6248) | — | Review |
| `solid.cam` | cam (external family) | — | — | Review |
| `surface.blend` | surface | 2: [a_g3_blend_at_a_curved_sheet_corner_keeps_both_seams](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/surface_boundary_tests.rs#L454) | — | Review |
| `surface.boundary` | surface_boundary | 16: [a_flat_face_of_a_surface_body_holds_a_sketch_that_follows_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_face_tests.rs#L1193) | — | Review |
| `surface.chamfer` | surface | — | — | Review |
| `surface.extend` | surface | 1: [faces_named_from_geometry_give_unknown](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs#L1030) | — | Review |
| `surface.extrude` | surface | 21: [a_surface_body_through_a_solid_is_unchecked_not_clear](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs#L1961) | — | Review |
| `surface.fair` | surface | — | — | Review |
| `surface.fillet` | surface | — | — | Review |
| `surface.loft` | surface | 3: [a_loft_connector_turns_the_square_to_circle_walls_and_none_change_nothing](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L7176) | — | Review |
| `surface.match` | surface_match | — | — | Review |
| `surface.midsurface` | surface | — | — | Review |
| `surface.midsurface_analyze` | surface | — | — | Review |
| `surface.morph` | surface_morph | — | — | Review |
| `surface.offset` | surface | — | — | Review |
| `surface.offset_curve` | surface_offset_curve | — | — | Review |
| `surface.patch` | surface | 3: [a_side_face_of_a_thickened_surface_takes_an_extrude](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_face_tests.rs#L936) | — | Review |
| `surface.reverse_normal` | surface | — | — | Review |
| `surface.revolve` | surface | 1: [open_bodies_have_no_inertia_and_leave_the_closed_ones_alone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs#L720) | — | Review |
| `surface.ruled` | surface | 1: [a_circle_of_four_arcs_is_a_flat_disc_that_stitches](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/surface_boundary_tests.rs#L574) | — | Review |
| `surface.stitch` | surface | 2: [a_boundary_surface_and_a_loft_surface_on_one_curve_stitch](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/surface_boundary_tests.rs#L407) | — | Review |
| `surface.sweep` | surface | — | — | Review |
| `surface.thicken` | surface | 3: [a_rib_or_raised_cell_grid_apart_from_its_body_says_it_left_pieces](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L5604) | — | Review |
| `surface.trim` | surface | — | — | Review |
| `surface.unstitch` | surface | — | — | Review |
| `surface.untrim` | surface | — | — | Review |
| `weld.create` | weld | 1: [the_status_is_filled_when_asked_for_and_filters_the_list](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/weld_export_tests.rs#L317) | — | Review |
| `weld.delete` | weld | — | — | Review |
| `weld.execution_class` | weld | — | — | Review |
| `weld.export` | weld_export | — | — | Review |
| `weld.import_points` | weld_import | — | — | Review |
| `weld.size_up_to` | weld | — | — | Review |
| `weld.status` | weld | 2: [the_status_is_filled_when_asked_for_and_filters_the_list](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/weld_export_tests.rs#L317) | — | Review |
| `weld.symbol.place` | weld | — | — | Review |

## Host / interactive

| SolidCraft command | Registry family | Upstream test bodies / example | CBPF source lead | Triage |
| --- | --- | --- | --- | --- |
| `annotation.begin` | annotation_mode | 2: [annotate_mode_finishes_as_one_undo_step_cancels_back_and_ends_for_another_edit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L288) | — | Review |
| `annotation.cancel` | annotation_mode | 1: [annotate_mode_finishes_as_one_undo_step_cancels_back_and_ends_for_another_edit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L288) | — | Review |
| `annotation.finish` | annotation_mode | 1: [annotate_mode_finishes_as_one_undo_step_cancels_back_and_ends_for_another_edit](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs#L288) | — | Review |
| `appearance.paint` | render_ui | — | — | Review |
| `appearance.pick_up` | render_ui | — | — | Review |
| `assemble.begin` | assemble_mode | 6: [a_marker_names_every_move_it_takes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L58) | — | Review |
| `assemble.cancel` | assemble_mode | 3: [assemble_mode_blocks_geometry_commands_until_it_is_finished](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L99) | — | Review |
| `assemble.finish` | assemble_mode | 3: [a_marker_names_every_move_it_takes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L58) | — | Review |
| `body.rename` | browser | 45: [renamed_pattern_outputs_and_later_body_operands_follow_clone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L333) | [commands/naming.py:53](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/naming.py#L53) | Literal lead |
| `body.repair` | browser | — | — | Review |
| `browser.collapse_all` | browser | — | — | Review |
| `browser.expand_all` | browser | 1: [component_origins_keep_nested_copies_and_visibility_separate](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L25) | — | Review |
| `browser.find` | browser | — | — | Review |
| `browser.group` | browser | 2: [insert_design_carries_body_groups_through_save_collisions_updates_and_structure](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2630) | — | Review |
| `browser.isolate` | browser | — | — | Review |
| `browser.move` | browser | 1: [insert_design_carries_body_groups_through_save_collisions_updates_and_structure](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2630) | — | Review |
| `browser.opacity` | browser | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `browser.order` | browser | — | — | Review |
| `browser.rename_group` | browser | — | — | Review |
| `browser.show_hidden_at` | browser | — | — | Review |
| `browser.toggle_planes` | browser | — | — | Review |
| `browser.toggle_reference` | browser | — | — | Review |
| `browser.ungroup` | browser | — | — | Review |
| `browser.unisolate` | browser | — | — | Review |
| `browser.visibility` | browser | 48: [a_linked_assembly_shows_each_placement_as_it_saved_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs#L2755) | — | Review |
| `canvas.calibrate` | sketch_canvas | — | — | Review |
| `canvas.decal` | sketch_canvas | 2: [linked_designs_bring_their_canvases_and_decals](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L313) | — | Review |
| `canvas.delete` | sketch_canvas | 1: [update_links_follows_the_canvases_a_linked_design_brings](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L367) | — | Review |
| `canvas.edit` | sketch_canvas | 1: [urdf_writes_decals_as_textured_visuals](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/urdf_tests.rs#L46) | — | Review |
| `canvas.frame_sketch` | sketch_canvas | 1: [linked_designs_bring_their_canvases_and_decals](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L313) | — | Review |
| `canvas.insert` | sketch_canvas | 10: [linked_designs_bring_their_canvases_and_decals](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs#L313) | — | Review |
| `canvas.straighten` | sketch_canvas | — | — | Review |
| `canvas.to_sketch` | canvas_sketch | — | — | Review |
| `document.certify_geometry` | browser | 1: [bench_arc_fit_sampled_against_proved](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_dxf_tests.rs#L1636) | — | Review |
| `document.units` | browser | 28: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `drawing.annotations.align` | drawing_ui | — | — | Upstream placeholder |
| `drawing.annotations.space` | drawing_ui | — | — | Upstream placeholder |
| `drawing.balloon` | drawing_ui | — | — | Upstream placeholder |
| `drawing.balloon.auto` | drawing_ui | — | — | Upstream placeholder |
| `drawing.centre_mark` | drawing_ui | — | — | Upstream placeholder |
| `drawing.check.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.datum` | drawing_ui | — | — | Upstream placeholder |
| `drawing.dimension` | drawing_ui | — | — | Upstream placeholder |
| `drawing.dimension.chain` | drawing_ui | — | — | Upstream placeholder |
| `drawing.dimension.from_model.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.dimension.suggest` | drawing_ui | — | — | Upstream placeholder |
| `drawing.dimension.tidy` | drawing_ui | — | — | Upstream placeholder |
| `drawing.gdt` | drawing_ui | — | — | Upstream placeholder |
| `drawing.hatch` | drawing_ui | — | — | Upstream placeholder |
| `drawing.hole_callout.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.image` | drawing_ui | — | — | Upstream placeholder |
| `drawing.leader` | drawing_ui | — | — | Upstream placeholder |
| `drawing.line` | drawing_ui | — | — | Upstream placeholder |
| `drawing.note` | drawing_ui | — | — | Upstream placeholder |
| `drawing.note.chamfer` | drawing_ui | — | — | Upstream placeholder |
| `drawing.parts_list` | drawing_ui | — | — | Upstream placeholder |
| `drawing.parts_list.renumber` | drawing_ui | — | — | Upstream placeholder |
| `drawing.replace_model` | drawing_ui | — | — | Upstream placeholder |
| `drawing.resources` | drawing_ui | — | — | Upstream placeholder |
| `drawing.revise.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.revision` | drawing_ui | — | — | Upstream placeholder |
| `drawing.revision_table` | drawing_ui | — | — | Upstream placeholder |
| `drawing.revision.tag.add.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.sheet_sketch` | drawing_ui | — | — | Upstream placeholder |
| `drawing.surface_texture` | drawing_ui | — | — | Upstream placeholder |
| `drawing.table.edit.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.update.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.auxiliary.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.base.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.copy_to_sheet.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.detail.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.draft` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.flat_pattern` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.move_to_sheet.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.pictorial` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.projected.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.view.section.planned` | drawing_ui | — | — | Upstream placeholder |
| `drawing.views.align` | drawing_ui | — | — | Upstream placeholder |
| `drawing.weld` | drawing_ui | — | — | Upstream placeholder |
| `file.import` | plugin | — | — | Review |
| `layout.apply` | panels | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `layout.delete` | panels | — | — | Review |
| `layout.get` | panels | — | — | Review |
| `layout.reset` | panels | — | — | Review |
| `layout.save` | panels | — | — | Review |
| `layout.workspace.select` | panels | — | — | Review |
| `markup.add` | markups | 13: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.delete` | markups | 3: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.edit` | markups | 2: [an_agent_says_it_in_280_characters_and_only_the_maker_changes_the_note](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L237) | — | Review |
| `markup.image` | markups | 3: [a_picture_is_attached_listed_and_taken_off](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L255) | — | Review |
| `markup.list` | markups | 4: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.reject` | markups | 2: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.reopen` | markups | 2: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.reply` | markups | 3: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `markup.resolve` | markups | 3: [a_markup_is_added_replied_to_closed_reopened_and_deleted_without_touching_the_design](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs#L39) | — | Review |
| `model.mesh` | plugin | — | — | Review |
| `occurrence.enable` | browser | 1: [disabling_a_placement_keeps_it_in_the_assembly_and_undoes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L4121) | — | Review |
| `panel.action` | panels | — | — | Review |
| `panel.activate` | panels | — | — | Review |
| `panel.close` | panels | — | — | Review |
| `panel.collapse` | panels | — | — | Review |
| `panel.dismiss` | panels | — | — | Review |
| `panel.float` | panels | — | — | Review |
| `panel.focus` | panels | — | — | Review |
| `panel.focus.next` | panels | — | — | Review |
| `panel.focus.previous` | panels | — | — | Review |
| `panel.list` | panels | — | — | Review |
| `panel.move` | panels | — | — | Review |
| `panel.move.next_zone` | panels | — | — | Review |
| `panel.native_close` | panels | — | — | Review |
| `panel.open` | panels | — | — | Review |
| `panel.peek` | panels | — | — | Review |
| `panel.popout` | panels | — | — | Review |
| `panel.reset_pair` | panels | — | — | Review |
| `panel.resize` | panels | — | — | Review |
| `panel.resize_pair` | panels | — | — | Review |
| `panel.sash.down` | panels | — | — | Review |
| `panel.sash.left` | panels | — | — | Review |
| `panel.sash.reset` | panels | — | — | Review |
| `panel.sash.right` | panels | — | — | Review |
| `panel.sash.up` | panels | — | — | Review |
| `panel.toggle` | panels | — | — | Review |
| `plugin.check` | plugin | — | — | Review |
| `plugin.edit` | plugin | — | — | Review |
| `plugin.grants` | plugin | — | — | Review |
| `plugin.inspect` | plugin | — | — | Review |
| `plugin.install` | plugin | — | — | Review |
| `plugin.list` | plugin | — | — | Review |
| `plugin.precompile` | plugin | — | — | Review |
| `plugin.preview` | plugin | — | — | Review |
| `plugin.remove` | plugin | — | — | Review |
| `plugin.revoke` | plugin | — | — | Review |
| `plugin.run` | plugin | — | — | Review |
| `plugin.screen` | plugin | — | — | Review |
| `plugin.screen_run` | plugin | — | — | Review |
| `plugin.screens` | plugin | — | — | Review |
| `plugin.tools` | plugin | — | — | Review |
| `render.batch` | render_ui | 2: [native_batch_rechecks_arbitrary_current_guard_with_full_arena_restored_negative_zero_params](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L3728) | — | Review |
| `render.compare` | render_ui | — | — | Review |
| `render.compare.divider` | render_ui | — | — | Review |
| `render.lights.mute` | render_ui | 1: [render_lights_visibility_commands_validate_and_echo_without_document_or_history_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L194) | — | Review |
| `render.lights.solo` | render_ui | 1: [render_lights_visibility_commands_validate_and_echo_without_document_or_history_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs#L194) | — | Review |
| `render.output.size` | render_ui | — | — | Review |
| `render.preflight.copy` | render_ui | — | — | Review |
| `render.result.close` | render_ui | — | — | Review |
| `render.result.discard` | render_ui | — | — | Review |
| `render.result.select` | render_ui | — | — | Review |
| `render.result.view` | render_ui | 1: [saved_cpu_denoise_reports_its_actual_native_request_and_keeps_regrade_raw](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs#L1729) | — | Review |
| `selection.get` | selection | 8: [empty_selection_is_an_empty_list](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L2923) | — | Review |
| `settings.profile.apply` | settings | — | — | Review |
| `settings.profile.delete` | settings | — | — | Review |
| `settings.profile.export` | settings | — | — | Review |
| `settings.profile.import` | settings | — | — | Review |
| `settings.profile.list` | settings | — | — | Review |
| `settings.profile.rename` | settings | — | — | Review |
| `settings.profile.save` | settings | — | — | Review |
| `sketch.brush_3d` | sketch_3d::ink | 2: [ink_scale_keeps_the_center_of_the_active_occurrence](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L1969) | — | Review |
| `sketch.copy` | sketch_clipboard | 5: [an_open_group_keeps_the_outside_still_and_takes_what_is_made_in_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3221) | — | Review |
| `sketch.cut` | sketch_clipboard | — | — | Review |
| `sketch.edit_ink` | sketch_3d::ink | — | — | Review |
| `sketch.erase_ink` | sketch_3d::ink | 1: [ink_erase_removes_the_named_stroke_and_undo_restores_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L1993) | — | Review |
| `sketch.move_ink` | sketch_3d::ink | — | — | Review |
| `sketch.paste` | sketch_clipboard | 5: [an_open_group_keeps_the_outside_still_and_takes_what_is_made_in_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L3221) | — | Review |
| `sketch.paste_ink` | sketch_3d::ink | 2: [ink_paste_clears_the_whole_body_selection](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L1983) | — | Review |
| `sketch.redefine` | browser | 12: [coil_profile_plane_redefined_onto_xy_rebuilds_as_a_twisted_extrusion](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L4961) | — | Review |
| `sketch.replace` | sketch_clipboard | — | — | Review |
| `sketch.scale_ink` | sketch_3d::ink | 1: [ink_scale_keeps_the_center_of_the_active_occurrence](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs#L1969) | — | Review |
| `storage.delete_blob` | plugin_storage | — | — | Review |
| `storage.get` | plugin_storage | — | — | Review |
| `storage.list` | plugin_storage | — | — | Review |
| `storage.patch` | plugin_storage | — | — | Review |
| `storage.set` | plugin_storage | — | — | Review |
| `tab.layout.apply` | tab_layouts | — | — | Review |
| `tab.layout.list` | tab_layouts | — | — | Review |
| `tab.layout.remove` | tab_layouts | — | — | Review |
| `tab.layout.rename` | tab_layouts | — | — | Review |
| `tab.layout.save` | tab_layouts | — | — | Review |
| `tab.view.activate` | tab_views | — | — | Review |
| `tab.view.beside` | tab_views | — | — | Review |
| `tab.view.close` | tab_views | — | — | Review |
| `tab.view.close_others` | tab_views | — | — | Review |
| `tab.view.close_right` | tab_views | — | — | Review |
| `tab.view.collapse` | tab_views | — | — | Review |
| `tab.view.duplicate` | tab_views | — | — | Review |
| `tab.view.equal_sizes` | tab_views | — | — | Review |
| `tab.view.layout` | tab_views | — | — | Review |
| `tab.view.link` | tab_views | — | — | Review |
| `tab.view.list` | tab_views | — | — | Review |
| `tab.view.move` | tab_views | — | — | Review |
| `tab.view.move_to_window` | tab_views | — | — | Review |
| `tab.view.open` | tab_views | — | — | Review |
| `tab.view.pop_out` | tab_views | — | — | Review |
| `tab.view.rename` | tab_views | — | — | Review |
| `tab.view.reopen` | tab_views | — | — | Review |
| `tab.view.reset_cameras` | tab_views | — | — | Review |
| `tab.window.clean` | tab_views | — | — | Review |
| `tab.window.close` | tab_views | — | — | Review |
| `tab.window.focus` | tab_views | — | — | Review |
| `tab.window.list` | tab_views | — | — | Review |
| `tab.window.move_to_display` | tab_views | — | — | Review |
| `tab.window.options` | tab_views | — | — | Review |
| `tab.window.rename` | tab_views | — | — | Review |
| `tab.window.set_options` | tab_views | — | — | Review |
| `timeline.add` | script | 16: [draft_accepts_slot_walls_from_near_semicircular_sketch_arcs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L6604) | [configuration.py:199](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/configuration.py#L199) | Literal lead |
| `timeline.copy` | clipboard | 16: [paste_keeps_a_bore_in_a_component_turned_about_x](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L938) | — | Review |
| `timeline.export_script` | script | 15: [gusset_recorded_type_name_replays](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs#L9830) | — | Review |
| `timeline.paste` | clipboard | 15: [paste_keeps_a_bore_in_a_component_turned_about_x](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs#L938) | — | Review |
| `view.ambient_occlusion` | view_navigation | — | — | Review |
| `view.angle_readout` | view_navigation | — | — | Review |
| `view.apply` | browser | 2: [an_animation_is_drawn_from_the_camera_given](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs#L1247) | — | Review |
| `view.back` | view_navigation | — | — | Review |
| `view.bottom` | view_navigation | — | — | Review |
| `view.browser` | view_navigation | — | — | Review |
| `view.delete` | browser | — | — | Review |
| `view.fit` | view_navigation | 1: [assemble_mode_blocks_geometry_commands_until_it_is_finished](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs#L99) | — | Review |
| `view.frame` | browser | — | — | Review |
| `view.front` | view_navigation | — | — | Review |
| `view.graphics_preset` | view_navigation | — | — | Review |
| `view.grid` | view_navigation | — | — | Review |
| `view.ground_shadow` | view_navigation | — | — | Review |
| `view.history_layout` | view_navigation | — | — | Review |
| `view.home` | view_navigation | — | — | Review |
| `view.isolate_others` | view_navigation | — | — | Review |
| `view.isometric` | view_navigation | — | — | Review |
| `view.layout` | view_navigation | — | — | Review |
| `view.left` | view_navigation | — | — | Review |
| `view.list` | browser | — | — | Review |
| `view.navigate` | view_navigation | — | — | Review |
| `view.navigation_bar` | view_navigation | — | — | Review |
| `view.navigator` | view_navigation | — | — | Review |
| `view.next_tab` | view_navigation | — | — | Review |
| `view.normal_to` | view_navigation | 2: [component_origin_picks_use_world_geometry_and_follow_the_placement](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L73) | — | Review |
| `view.orbit_mode` | view_navigation | — | — | Review |
| `view.origin_axes_across_view` | view_navigation | — | — | Review |
| `view.pan_mode` | view_navigation | — | — | Review |
| `view.parts_library` | view_navigation | — | — | Review |
| `view.perspective` | view_navigation | — | — | Review |
| `view.pick` | view_pick | 1: [each_action_computes_only_the_features_it_changes](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L4772) | [executors/solid.py:465](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/executors/solid.py#L465) | Literal lead |
| `view.plane_size` | browser | — | — | Review |
| `view.previous_tab` | view_navigation | — | — | Review |
| `view.rename` | browser | — | — | Review |
| `view.render_browser` | view_navigation | — | — | Review |
| `view.render_dock` | view_navigation | — | — | Review |
| `view.render_focus` | view_navigation | — | — | Review |
| `view.render_frame` | view_navigation | — | — | Review |
| `view.render_inspector` | view_navigation | — | — | Review |
| `view.render_live` | view_navigation | — | — | Review |
| `view.render_select` | view_navigation | — | — | Review |
| `view.render_stage` | view_navigation | — | — | Review |
| `view.reset_home` | browser | — | — | Review |
| `view.review` | view_navigation | — | — | Review |
| `view.ribbon_tabs_only` | view_navigation | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `view.right` | view_navigation | — | — | Review |
| `view.save` | browser | — | — | Review |
| `view.scale_bar` | view_navigation | — | — | Review |
| `view.set_compass` | tab_views | — | — | Review |
| `view.set_home` | browser | — | — | Review |
| `view.shots_strip` | view_navigation | — | — | Review |
| `view.spin` | view_navigation | — | — | Review |
| `view.status_details` | view_navigation | — | — | Review |
| `view.status_items` | view_navigation | — | — | Review |
| `view.timeline` | view_navigation | — | — | Review |
| `view.tool` | view_navigation | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `view.tool.zoom` | view_navigation | — | — | Review |
| `view.toolbar_reset_all` | view_navigation | — | — | Review |
| `view.top` | view_navigation | — | — | Review |
| `view.visual_style` | view_navigation | 1: [command_choices_check_the_argument_each_menu_row_represents](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs#L17) | — | Review |
| `view.zoom_mode` | view_navigation | — | — | Review |
| `window.options.use_as_default` | tab_views | — | — | Review |

## Next review rule

Resolve modeling-candidate rows by public contract and behavior, not by mechanically implementing command wrappers. Record source and result types, ownership, parameter combinations, composed operations, upstream test assertions, existing CBPF test IDs and observed execution evidence. Mark explicit scope exclusions separately. The current cross-operation review prioritizes applied-feature composition and result cardinality before new isolated commands.
