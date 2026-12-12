# SolidCraft command test inventory — S140 audit

Pinned upstream source: `4779e45a4dc7e81bded1b43a708281fc55cd3988`, issue #947. Inventory of 120 files ending in `_tests.rs` under `crates/engine/src/cmd/`, discovered from the untruncated Git tree. Counts are ordinary Rust test declarations, not executed tests or behavior-equivalence claims. Parameterized/macro-generated tests, inline tests in implementation files, and tests outside this directory are not included. Individual behavior disposition remains in the capability matrix; zero names is not proof of no coverage. This inventory is not a new verification authority or test infrastructure.

| Upstream source file | Ordinary test declarations | Inventory state |
| --- | ---: | --- |
| [board_import_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs) | 21 | Read; behavior mapping open |
| [body_face_at_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/body_face_at_tests.rs) | 8 | Read; behavior mapping open |
| [bom_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs) | 74 | Read; behavior mapping open |
| [clearance_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs) | 50 | Read; behavior mapping open |
| [compare_picture_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_picture_tests.rs) | 18 | Read; behavior mapping open |
| [compare_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_tests.rs) | 15 | Read; behavior mapping open |
| [component_clone_assembly_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs) | 12 | Read; behavior mapping open |
| [component_clone_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs) | 44 | Read; behavior mapping open |
| [component_drag_perf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_drag_perf_tests.rs) | 6 | Read; behavior mapping open |
| [component_link_materials_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_materials_tests.rs) | 2 | Read; behavior mapping open |
| [component_link_reads_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_reads_tests.rs) | 19 | Read; behavior mapping open |
| [component_link_tree_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs) | 64 | Read; behavior mapping open |
| [component_properties_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs) | 38 | Read; behavior mapping open |
| [component_relink_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs) | 123 | Read; behavior mapping open |
| [component_transfer_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs) | 55 | Read; behavior mapping open |
| [contact_sweep_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs) | 33 | Read; behavior mapping open |
| [drawing_balloon_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs) | 31 | Read; behavior mapping open |
| [drawing_break_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs) | 11 | Read; behavior mapping open |
| [drawing_centre_mark_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs) | 14 | Read; behavior mapping open |
| [drawing_check_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs) | 46 | Read; behavior mapping open |
| [drawing_dimension_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs) | 131 | Read; behavior mapping open |
| [drawing_export_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs) | 53 | Read; behavior mapping open |
| [drawing_gdt_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs) | 27 | Read; behavior mapping open |
| [drawing_hardware_callout_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_hardware_callout_tests.rs) | 12 | Read; behavior mapping open |
| [drawing_image_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs) | 12 | Read; behavior mapping open |
| [drawing_model_dimensions_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_model_dimensions_tests.rs) | 15 | Read; behavior mapping open |
| [drawing_note_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_note_tests.rs) | 34 | Read; behavior mapping open |
| [drawing_revision_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_revision_tests.rs) | 12 | Read; behavior mapping open |
| [drawing_sheet_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_sheet_tests.rs) | 13 | Read; behavior mapping open |
| [drawing_symbol_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_symbol_tests.rs) | 16 | Read; behavior mapping open |
| [drawing_table_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_table_tests.rs) | 28 | Read; behavior mapping open |
| [drawing_template_import_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_template_import_tests.rs) | 4 | Read; behavior mapping open |
| [drawing_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs) | 144 | Read; behavior mapping open |
| [drawing_view_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs) | 227 | Read; behavior mapping open |
| [edit_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs) | 146 | Read; behavior mapping open |
| [extrude_convention_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs) | 24 | Read; behavior mapping open |
| [face_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/face_tests.rs) | 56 | Read; behavior mapping open |
| [features_more_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs) | 242 | Read; behavior mapping open |
| [fillet_connected_rounds_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs) | 23 | Read; behavior mapping open |
| [frame_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs) | 448 | Read; behavior mapping open |
| [interference_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/interference_tests.rs) | 36 | Read; behavior mapping open |
| [join_pieces_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/join_pieces_tests.rs) | 8 | Read; behavior mapping open |
| [joint_edge_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joint_edge_tests.rs) | 5 | Read; behavior mapping open |
| [joint_frames_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joint_frames_tests.rs) | 2 | Read; behavior mapping open |
| [joints_apply_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_apply_tests.rs) | 8 | Read; behavior mapping open |
| [joints_as_built_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_as_built_tests.rs) | 2 | Read; behavior mapping open |
| [joints_cam_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_cam_tests.rs) | 15 | Read; behavior mapping open |
| [joints_coupling_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_coupling_tests.rs) | 15 | Read; behavior mapping open |
| [joints_exprs_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_exprs_tests.rs) | 11 | Read; behavior mapping open |
| [joints_face_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs) | 47 | Read; behavior mapping open |
| [joints_keep_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_keep_tests.rs) | 11 | Read; behavior mapping open |
| [joints_point_x_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_point_x_tests.rs) | 2 | Read; behavior mapping open |
| [joints_reach_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_reach_tests.rs) | 31 | Read; behavior mapping open |
| [joints_relations_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_relations_tests.rs) | 27 | Read; behavior mapping open |
| [joints_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs) | 198 | Read; behavior mapping open |
| [joints_turn_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_turn_tests.rs) | 2 | Read; behavior mapping open |
| [libraries_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/libraries_tests.rs) | 15 | Read; behavior mapping open |
