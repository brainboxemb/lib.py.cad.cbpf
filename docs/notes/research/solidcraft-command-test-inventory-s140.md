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
