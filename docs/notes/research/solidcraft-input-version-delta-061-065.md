# Versioned SolidCraft functional input and 0.65.0 delta preparation

2026-12-15 — #947/#948, continuation #1106. Research and maintenance procedure, not a new numbered milestone or product contract.

## Preserve the baseline

| Identity | Value |
| --- | --- |
| Original upstream release | 0.61.0 |
| Original upstream commit | `4779e45a4dc7e81bded1b43a708281fc55cd3988` |
| Original CBPF input matrix | [160d7527](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/160d7527d1385fab51b2b115b8295188035777cb/docs/notes/research) |
| Original scope | 1134 command IDs, 377 modeling candidates, 41 functional and 30 detailed composition scenarios |
| Qualified CBPF baseline | S178; see [reconciliation](solidcraft-input-matrix-reconciliation-s178.md) for accepted revision, runtime and execution evidence |
| Target release | [SolidCraft 0.65.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.65.0), published 2026-12-15 00:54 UTC |
| Target upstream commit | `21255f2de0b0f88dd3c46a7cec46fe42fcbf8677` (tag resolved directly) |
| Target runtime qualification | Not performed; ci.yml remains 0.61.0, Docker v0.3.14 |

Finish the original 377-ID review and close or explicitly route its variant obligations. Do not silently substitute evidence from a new release. Preserve the original IDs even if a command is renamed or removed. The target delta can be collected in parallel as research; it must not alter the original completion denominator.

## Measured initial source delta

Both recursive Git trees were read at exact commits and returned without truncation. Counts are blob paths compared by SHA (a rename is counted as a removal and addition; modes and semantic equivalence were not evaluated). The root rows below overlap the all-files row, and the historical test subset overlaps command sources.

| Source scope | 0.61.0 | 0.65.0 | Added | Removed | Modified |
| --- | ---: | ---: | ---: | ---: | ---: |
| All blob paths | 18753 | 19279 | 579 | 53 | 2080 |
| crates/engine/src/cmd/ | 372 | 389 | 17 | 0 | 201 |
| crates/engine/src/schema/ | 209 | 213 | 4 | 0 | 63 |
| crates/engine/tests/unit/ | 228 | 231 | 3 | 0 | 62 |
| crates/sketch/ | 86 | 88 | 2 | 0 | 27 |
| tests/kernel-cases/ | 2497 | 2497 | 0 | 0 | 12 |
| Historical cmd/**/*_tests.rs subset | 120 | 130 | 10 | 0 | 72 |

These are file changes, not command or capability changes. The historical inventory excluded inline tests, schema tests, other engine unit tests and kernel cases. Extend discovery at the original pin first, then use the same discovery rules for the target release so that changes in methodology are not attributed to the release.

## Initial command registration delta

Comparison of both pinned `crates/engine/src/cmd/mod.rs` files identifies four added registered command slices and no removed slice in the line comparison. Read the four target modules; the following eight IDs are declared there. This is a partial registration delta: existing modules can add, remove, rename or change commands, and the complete 1134-ID comparison has not yet been rerun.

| Target module | Declared IDs | Preliminary routing |
| --- | --- | --- |
| [drag_scope.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drag_scope.rs) | assembly.drag_scope | Host candidate; inline test asserts scope echo, invalid input refusal and unchanged design/history. Not evidence of joint motion. |
| [model_select.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select.rs) | model.select | Associative reference/inspection candidate; handler contract combines filters and requires exact cardinality for mode one. Direct geometry, ambiguity and persistence evidence still needed. |
| [face_dxf.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf.rs) | file.export_face_dxf | Export candidate; handler projects a planar solid face and writes exact DXF curves without modifying design; mesh/surface/nonplanar rejected. Tests not yet reviewed. |
| [drawing_centre_circle.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs) | drawing.center_circle.add, drawing.center_circle.edit, drawing.center_circle.inspect, drawing.center_circle.remove, drawing.center_marks.from_holes | Drawing/annotation candidates; inspect reference lifecycle and geometry versus paper annotation; tests not yet reviewed. |

Release notes additionally identify leads requiring variant-level delta review: revolve termination by plane/face; straight-line spacing on path patterns; per-bend K-factor or allowance; occurrence move until contact; exploded placement and flexible link references; shell/offset/move face/draft/delete-face corrections; section views; G2 fillet performance. These are release-note leads only, not verified changes relative to 0.61.0. Intermediate releases must be covered by the exact source comparison even when absent from the latest release notes.

## Repeatable maintenance procedure

1. Record immutable previous and target engine commit, release, actual runtime version/digest (if executed), CBPF revision, original matrix revision and discovery rule version. Maintain the existing #947/#948 workstream; do not fork the architecture roadmap.
2. Enumerate the complete registered command slices at each pin. Resolve direct and constant IDs, macros, aliases and placeholders; compare a runtime registry if available. Retain the raw inventory and report unresolved declarations. Check uniqueness and account for every previous ID and every target ID.
3. Enumerate test sources and case manifests under command, schema, engine unit, sketch and relevant kernel roots, including inline tests and referenced fixtures. Record function names and assertion ranges at immutable commits; identify generated tests and unresolved mappings separately. Compare the same rules on both releases. File hash changes are a candidate filter, not evidence that behavior changed; follow shared dependency changes and affected callers.
4. Join by stable command ID and explicit variant identity. Record unchanged, added, removed, renamed, schema changed, behavior changed, evidence changed, or unresolved. Keep prior evidence and mark whether it is historical, revalidated by source, or newly executed. A command with unchanged implementation may change through a dependency. Never auto-close a row merely because its file is unchanged.
5. For each affected functional variant preserve original scenario/composition IDs, input roles, result cardinality, ownership, references, downstream composition, parameter replay and failure behavior. Distinguish genuine engine restrictions, CBPF restrictions, unimplemented cases, unverified cases and approved exclusions. Store the proposed public contract separately from observed backend behavior.
6. Reconcile with current CBPF source and actual accepted runtime. For each actionable change record the proposed roadmap disposition, reason, witness and review trigger. A new upstream release does not approve any public feature or runtime migration.
7. For target runtime adoption use the existing approved compatibility and qualification process, with exact target image/digest and independent geometry assertions. Preserve old accepted snapshots and evidence. Record the new accepted source and evidence only after the existing gates pass.
8. Keep the existing plan closure table authoritative. Each later delta records its predecessor, scope and completeness; carry open rows forward, including removals and changed assumptions. Do not recalculate original completion using the target command count.

For a reproducible future ledger, the minimum row fields are stable command/variant ID, prior and target source pins, source and assertion locators, evidence level, observed behavioral delta, current CBPF revision/contract, functional disposition, remaining witness, roadmap decision and review trigger. A machine-readable implementation of this ledger and automated registry/test discovery is a proposed follow-up only; no new CI or schema is introduced in this research PR.

## Exit criteria

- Original audit retains all 377 candidate IDs without duplicates and separately accounts for all 41/30 scenarios and variant obligations.
- Target delta accounts for every prior/target registry ID, test-discovery coverage and changed functional contracts, including intermediate releases.
- Unresolved registration, dependency or test mappings remain visible; no missing evidence is converted to an engine limitation.
- Maintainer can decide which functional gaps or newly supported variants to implement now versus later without redoing the original audit.

Current status: initial tree comparison and four new registry slices reviewed; full command delta, expanded test inventory, variant assertions, runtime qualification and roadmap decisions remain open.

## Expanded discovery boundary — path inventory checkpoint

After the first 377-ID assessment, both non-truncated recursive trees were enumerated again at the immutable pins above. The following **disjoint path groups** define the next discovery queue. Rust sources are candidate inputs to a content scan, not counts of test files, test functions or executable cases. Kernel case files may be fixtures, manifests or other inputs; their contents still need classification. This extends the historical method at both pins without conflating methodology changes with release changes.

| Discovery group | 0.61.0 paths | 0.65.0 paths | Added | Removed | Modified |
| --- | ---: | ---: | ---: | ---: | ---: |
| Historical command test files | 120 | 130 | 10 | 0 | 72 |
| Other Rust command sources (inline tests possible) | 252 | 259 | 7 | 0 | 129 |
| Engine schema Rust sources | 208 | 212 | 4 | 0 | 63 |
| Engine unit Rust sources | 228 | 231 | 3 | 0 | 62 |
| Other engine test Rust sources | 16 | 16 | 0 | 0 | 4 |
| Sketch crate Rust sources | 81 | 83 | 2 | 0 | 27 |
| Kernel cases (all files) | 2497 | 2497 | 0 | 0 | 12 |

### New, removed and modified paths

The path lists are deterministic, sorted lexically within each group. Paths not listed in these groups have not been ruled out as dependencies or evidence. The unchanged paths are available by subtracting the changed sets from the respective pinned tree; unchanged hashes do not establish unchanged behavior through dependencies.

#### Historical command test files

**Added (10)**

```text
crates/engine/src/cmd/also_export_tests.rs
crates/engine/src/cmd/clearance_reuse_tests.rs
crates/engine/src/cmd/clearance_unmeshed_tests.rs
crates/engine/src/cmd/face_dxf_tests.rs
crates/engine/src/cmd/joints_drive_kept_tests.rs
crates/engine/src/cmd/model_select_tests.rs
crates/engine/src/cmd/open_kept_tests.rs
crates/engine/src/cmd/open_saved_model_pass_tests.rs
crates/engine/src/cmd/save_refresh_tests.rs
crates/engine/src/cmd/split_files_tests.rs
```

**Removed (0)**

None.

**Modified (72)**

```text
crates/engine/src/cmd/bom_tests.rs
crates/engine/src/cmd/clearance_tests.rs
crates/engine/src/cmd/component_clone_assembly_tests.rs
crates/engine/src/cmd/component_clone_tests.rs
crates/engine/src/cmd/component_link_reads_tests.rs
crates/engine/src/cmd/component_link_tree_tests.rs
crates/engine/src/cmd/component_properties_tests.rs
crates/engine/src/cmd/component_relink_tests.rs
crates/engine/src/cmd/component_transfer_tests.rs
crates/engine/src/cmd/contact_sweep_tests.rs
crates/engine/src/cmd/drawing_balloon_tests.rs
crates/engine/src/cmd/drawing_centre_mark_tests.rs
crates/engine/src/cmd/drawing_check_tests.rs
crates/engine/src/cmd/drawing_dimension_tests.rs
crates/engine/src/cmd/drawing_export_tests.rs
crates/engine/src/cmd/drawing_gdt_tests.rs
crates/engine/src/cmd/drawing_hardware_callout_tests.rs
crates/engine/src/cmd/drawing_image_tests.rs
crates/engine/src/cmd/drawing_model_dimensions_tests.rs
crates/engine/src/cmd/drawing_note_tests.rs
crates/engine/src/cmd/drawing_symbol_tests.rs
crates/engine/src/cmd/drawing_table_tests.rs
crates/engine/src/cmd/drawing_template_import_tests.rs
crates/engine/src/cmd/drawing_tests.rs
crates/engine/src/cmd/drawing_view_tests.rs
crates/engine/src/cmd/edit_tests.rs
crates/engine/src/cmd/extrude_convention_tests.rs
crates/engine/src/cmd/face_tests.rs
crates/engine/src/cmd/features_more_tests.rs
crates/engine/src/cmd/fillet_connected_rounds_tests.rs
crates/engine/src/cmd/frame_tests.rs
crates/engine/src/cmd/interference_tests.rs
crates/engine/src/cmd/joints_as_built_tests.rs
crates/engine/src/cmd/joints_coupling_tests.rs
crates/engine/src/cmd/joints_exprs_tests.rs
crates/engine/src/cmd/joints_face_tests.rs
crates/engine/src/cmd/joints_reach_tests.rs
crates/engine/src/cmd/joints_relations_tests.rs
crates/engine/src/cmd/joints_tests.rs
crates/engine/src/cmd/libraries_tests.rs
crates/engine/src/cmd/mesh_tests.rs
crates/engine/src/cmd/motion_collide_tests.rs
crates/engine/src/cmd/motion_limits_tests.rs
crates/engine/src/cmd/motion_sweep_tests.rs
crates/engine/src/cmd/motion_tests.rs
crates/engine/src/cmd/occurrence_tests.rs
crates/engine/src/cmd/parameters_tests.rs
crates/engine/src/cmd/patterns_tests.rs
crates/engine/src/cmd/render/job_tests.rs
crates/engine/src/cmd/robot_links_tests.rs
crates/engine/src/cmd/script_tests.rs
crates/engine/src/cmd/sheet_dxf_tests.rs
crates/engine/src/cmd/sheet_recognize_tests.rs
crates/engine/src/cmd/sheet_surface_convert_tests.rs
crates/engine/src/cmd/sheet_surface_cut_tests.rs
crates/engine/src/cmd/sheet_tests.rs
crates/engine/src/cmd/sketch_3d_frame_tests.rs
crates/engine/src/cmd/sketch_constraints_tests.rs
crates/engine/src/cmd/sketch_corner_tests.rs
crates/engine/src/cmd/sketch_dimensioned_tests.rs
crates/engine/src/cmd/sketch_face_tests.rs
crates/engine/src/cmd/sketch_inspect_min_radius_tests.rs
crates/engine/src/cmd/sketch_link_manage_tests.rs
crates/engine/src/cmd/sketch_modify_tests.rs
crates/engine/src/cmd/sketch_pattern_tests.rs
crates/engine/src/cmd/sketch_project_tests.rs
crates/engine/src/cmd/sketch_ux_tests.rs
crates/engine/src/cmd/surface_boundary_tests.rs
crates/engine/src/cmd/urdf_tests.rs
crates/engine/src/cmd/view_dxf_tests.rs
crates/engine/src/cmd/weld_export_tests.rs
crates/engine/src/cmd/where_used_tests.rs
```

#### Other Rust command sources (inline tests possible)

**Added (7)**

```text
crates/engine/src/cmd/also_export.rs
crates/engine/src/cmd/component_clone_external.rs
crates/engine/src/cmd/drag_scope.rs
crates/engine/src/cmd/drawing_centre_circle.rs
crates/engine/src/cmd/face_dxf.rs
crates/engine/src/cmd/joints_drive_kept.rs
crates/engine/src/cmd/model_select.rs
```

**Removed (0)**

None.

**Modified (129)**

```text
crates/engine/src/cmd/annotation_check.rs
crates/engine/src/cmd/annotation_import.rs
crates/engine/src/cmd/assembly_constraint.rs
crates/engine/src/cmd/browser.rs
crates/engine/src/cmd/cell_grid.rs
crates/engine/src/cmd/clearance.rs
crates/engine/src/cmd/clipboard.rs
crates/engine/src/cmd/clipboard_foreign.rs
crates/engine/src/cmd/component.rs
crates/engine/src/cmd/component_align.rs
crates/engine/src/cmd/component_clone.rs
crates/engine/src/cmd/component_clone_assembly.rs
crates/engine/src/cmd/component_drag.rs
crates/engine/src/cmd/component_extract.rs
crates/engine/src/cmd/component_foreign.rs
crates/engine/src/cmd/component_link.rs
crates/engine/src/cmd/component_link_tree.rs
crates/engine/src/cmd/component_move_features.rs
crates/engine/src/cmd/component_properties.rs
crates/engine/src/cmd/config.rs
crates/engine/src/cmd/construct.rs
crates/engine/src/cmd/contact_sweep.rs
crates/engine/src/cmd/delete.rs
crates/engine/src/cmd/design_link.rs
crates/engine/src/cmd/documents.rs
crates/engine/src/cmd/dogbone.rs
crates/engine/src/cmd/drawing.rs
crates/engine/src/cmd/drawing_check.rs
crates/engine/src/cmd/drawing_dimension.rs
crates/engine/src/cmd/drawing_export.rs
crates/engine/src/cmd/drawing_hardware_callout.rs
crates/engine/src/cmd/drawing_model_dimensions.rs
crates/engine/src/cmd/drawing_note.rs
crates/engine/src/cmd/drawing_object.rs
crates/engine/src/cmd/drawing_scene.rs
crates/engine/src/cmd/drawing_sheet.rs
crates/engine/src/cmd/drawing_template_import.rs
crates/engine/src/cmd/drawing_ui.rs
crates/engine/src/cmd/drawing_view.rs
crates/engine/src/cmd/edit.rs
crates/engine/src/cmd/face.rs
crates/engine/src/cmd/fastener_stack.rs
crates/engine/src/cmd/features.rs
crates/engine/src/cmd/features_more.rs
crates/engine/src/cmd/file.rs
crates/engine/src/cmd/file_easyprint.rs
crates/engine/src/cmd/file_import.rs
crates/engine/src/cmd/file_library.rs
crates/engine/src/cmd/file_send.rs
crates/engine/src/cmd/file_split_step.rs
crates/engine/src/cmd/forms_prototype.rs
crates/engine/src/cmd/frame.rs
crates/engine/src/cmd/frame_end_plate.rs
crates/engine/src/cmd/free_occurrences.rs
crates/engine/src/cmd/gear_profile.rs
crates/engine/src/cmd/gears.rs
crates/engine/src/cmd/hole_stacks.rs
crates/engine/src/cmd/holes.rs
crates/engine/src/cmd/inspect.rs
crates/engine/src/cmd/interference.rs
crates/engine/src/cmd/join_pieces.rs
crates/engine/src/cmd/joints.rs
crates/engine/src/cmd/joints_inspect.rs
crates/engine/src/cmd/libraries.rs
crates/engine/src/cmd/markups.rs
crates/engine/src/cmd/material_properties.rs
crates/engine/src/cmd/materials.rs
crates/engine/src/cmd/measure_exact.rs
crates/engine/src/cmd/measure_sel.rs
crates/engine/src/cmd/mesh.rs
crates/engine/src/cmd/metadata.rs
crates/engine/src/cmd/mod.rs
crates/engine/src/cmd/mode.rs
crates/engine/src/cmd/motion.rs
crates/engine/src/cmd/motion_animation.rs
crates/engine/src/cmd/motion_sweep.rs
crates/engine/src/cmd/named_selection.rs
crates/engine/src/cmd/open_saved_model.rs
crates/engine/src/cmd/parameters.rs
crates/engine/src/cmd/parts.rs
crates/engine/src/cmd/plastic.rs
crates/engine/src/cmd/plugin.rs
crates/engine/src/cmd/print_face.rs
crates/engine/src/cmd/remove_history.rs
crates/engine/src/cmd/render.rs
crates/engine/src/cmd/render/jobs.rs
crates/engine/src/cmd/robot_links.rs
crates/engine/src/cmd/route_check.rs
crates/engine/src/cmd/scan_align.rs
crates/engine/src/cmd/script.rs
crates/engine/src/cmd/section.rs
crates/engine/src/cmd/sheet.rs
crates/engine/src/cmd/sketch.rs
crates/engine/src/cmd/sketch_3d.rs
crates/engine/src/cmd/sketch_canvas.rs
crates/engine/src/cmd/sketch_clipboard.rs
crates/engine/src/cmd/sketch_constraints.rs
crates/engine/src/cmd/sketch_construction.rs
crates/engine/src/cmd/sketch_create.rs
crates/engine/src/cmd/sketch_divide.rs
crates/engine/src/cmd/sketch_drag.rs
crates/engine/src/cmd/sketch_ends.rs
crates/engine/src/cmd/sketch_equation.rs
crates/engine/src/cmd/sketch_face.rs
crates/engine/src/cmd/sketch_group.rs
crates/engine/src/cmd/sketch_import.rs
crates/engine/src/cmd/sketch_inspect.rs
crates/engine/src/cmd/sketch_merge_lines.rs
crates/engine/src/cmd/sketch_modify.rs
crates/engine/src/cmd/sketch_pattern.rs
crates/engine/src/cmd/sketch_pierce.rs
crates/engine/src/cmd/sketch_project.rs
crates/engine/src/cmd/split_files.rs
crates/engine/src/cmd/state.rs
crates/engine/src/cmd/surface.rs
crates/engine/src/cmd/surface_analysis.rs
crates/engine/src/cmd/surface_match.rs
crates/engine/src/cmd/surface_morph.rs
crates/engine/src/cmd/surface_offset_curve.rs
crates/engine/src/cmd/sweep_clearance.rs
crates/engine/src/cmd/tab_slot.rs
crates/engine/src/cmd/thread_engagement.rs
crates/engine/src/cmd/vertex_chamfer.rs
crates/engine/src/cmd/view_dxf_arcs.rs
crates/engine/src/cmd/view_navigation.rs
crates/engine/src/cmd/view_pick.rs
crates/engine/src/cmd/weld.rs
crates/engine/src/cmd/weld_export.rs
crates/engine/src/cmd/where_used.rs
```

#### Engine schema Rust sources

**Added (4)**

```text
crates/engine/src/schema/drag_scope.rs
crates/engine/src/schema/drawing_centre_circle.rs
crates/engine/src/schema/face_dxf.rs
crates/engine/src/schema/model_select.rs
```

**Removed (0)**

None.

**Modified (63)**

```text
crates/engine/src/schema/align.rs
crates/engine/src/schema/browser.rs
crates/engine/src/schema/clearance.rs
crates/engine/src/schema/component.rs
crates/engine/src/schema/component_link.rs
crates/engine/src/schema/component_link_tests.rs
crates/engine/src/schema/config.rs
crates/engine/src/schema/delete.rs
crates/engine/src/schema/documents.rs
crates/engine/src/schema/drawing.rs
crates/engine/src/schema/drawing_dimension.rs
crates/engine/src/schema/drawing_dimension_tests.rs
crates/engine/src/schema/drawing_export.rs
crates/engine/src/schema/drawing_note.rs
crates/engine/src/schema/drawing_view.rs
crates/engine/src/schema/edit.rs
crates/engine/src/schema/end_plate.rs
crates/engine/src/schema/features.rs
crates/engine/src/schema/features_tests.rs
crates/engine/src/schema/file.rs
crates/engine/src/schema/free_occurrences.rs
crates/engine/src/schema/hole_stacks.rs
crates/engine/src/schema/holes.rs
crates/engine/src/schema/insert_mesh.rs
crates/engine/src/schema/insert_step.rs
crates/engine/src/schema/inspect.rs
crates/engine/src/schema/inspect_tests.rs
crates/engine/src/schema/interference.rs
crates/engine/src/schema/joint_sweep.rs
crates/engine/src/schema/joints.rs
crates/engine/src/schema/libraries.rs
crates/engine/src/schema/mod.rs
crates/engine/src/schema/motion.rs
crates/engine/src/schema/motion_play.rs
crates/engine/src/schema/motion_trace.rs
crates/engine/src/schema/plugin.rs
crates/engine/src/schema/print_face.rs
crates/engine/src/schema/render_camera.rs
crates/engine/src/schema/render_jobs.rs
crates/engine/src/schema/render_start_tests.rs
crates/engine/src/schema/route_check.rs
crates/engine/src/schema/save.rs
crates/engine/src/schema/save_mesh.rs
crates/engine/src/schema/save_mesh_tests.rs
crates/engine/src/schema/scan_align.rs
crates/engine/src/schema/select.rs
crates/engine/src/schema/sheet.rs
crates/engine/src/schema/sheet_tests.rs
crates/engine/src/schema/sketch.rs
crates/engine/src/schema/sketch_dimension.rs
crates/engine/src/schema/sketch_import.rs
crates/engine/src/schema/sketch_import_tests.rs
crates/engine/src/schema/sketch_inspect.rs
crates/engine/src/schema/sketch_session_tests.rs
crates/engine/src/schema/split.rs
crates/engine/src/schema/surface.rs
crates/engine/src/schema/surface_fillet.rs
crates/engine/src/schema/surface_midsurface.rs
crates/engine/src/schema/surface_offset_curve.rs
crates/engine/src/schema/tests.rs
crates/engine/src/schema/types.rs
crates/engine/src/schema/view_navigation.rs
crates/engine/src/schema/weld.rs
```

#### Engine unit Rust sources

**Added (3)**

```text
crates/engine/tests/unit/cmd/chamfer_smooth_pick_tests.rs
crates/engine/tests/unit/cmd/component_link_saved_tests.rs
crates/engine/tests/unit/cmd/countersunk_insert_tests.rs
```

**Removed (0)**

None.

**Modified (62)**

```text
crates/engine/tests/unit/boolean_regression_tests.rs
crates/engine/tests/unit/cmd/cell_grid_tests.rs
crates/engine/tests/unit/cmd/component_foreign_tests.rs
crates/engine/tests/unit/cmd/config_certificate_tests.rs
crates/engine/tests/unit/cmd/config_style_tests.rs
crates/engine/tests/unit/cmd/dogbone_tests.rs
crates/engine/tests/unit/cmd/face_join_tests.rs
crates/engine/tests/unit/cmd/finger_joint_tests.rs
crates/engine/tests/unit/cmd/free_occurrences_tests.rs
crates/engine/tests/unit/cmd/gears_tests.rs
crates/engine/tests/unit/cmd/hole_callout_tests.rs
crates/engine/tests/unit/cmd/hole_stacks_tests.rs
crates/engine/tests/unit/cmd/holes_tests.rs
crates/engine/tests/unit/cmd/loft_rails_tests.rs
crates/engine/tests/unit/cmd/mod.rs
crates/engine/tests/unit/cmd/model_axis_tests.rs
crates/engine/tests/unit/cmd/named_selection_tests.rs
crates/engine/tests/unit/cmd/revolve_convention_tests.rs
crates/engine/tests/unit/cmd/sheet_face_names_tests.rs
crates/engine/tests/unit/cmd/sketch_circle_edge_tests.rs
crates/engine/tests/unit/cmd/sketch_clipboard_tests.rs
crates/engine/tests/unit/cmd/surface_offset_curve_tests.rs
crates/engine/tests/unit/cmd/sweep_options_tests.rs
crates/engine/tests/unit/cmd/tab_slot_tests.rs
crates/engine/tests/unit/cmd/thin_extrude_tests.rs
crates/engine/tests/unit/cmd/thread_engagement_tests.rs
crates/engine/tests/unit/cmd/vertex_chamfer_tests.rs
crates/engine/tests/unit/construct_tests.rs
crates/engine/tests/unit/delete_face_tests.rs
crates/engine/tests/unit/drawing_dimension_tests.rs
crates/engine/tests/unit/face_name_tests.rs
crates/engine/tests/unit/hole_face_tests.rs
crates/engine/tests/unit/measure_surface_tests.rs
crates/engine/tests/unit/naming_history_tests.rs
crates/engine/tests/unit/panels/tests.rs
crates/engine/tests/unit/profile_curves_tests.rs
crates/engine/tests/unit/profile_fallback_tests.rs
crates/engine/tests/unit/schema/align_tests.rs
crates/engine/tests/unit/schema/browser_tests.rs
crates/engine/tests/unit/schema/clearance_tests.rs
crates/engine/tests/unit/schema/component_tests.rs
crates/engine/tests/unit/schema/config_tests.rs
crates/engine/tests/unit/schema/coverage_tests.rs
crates/engine/tests/unit/schema/delete_tests.rs
crates/engine/tests/unit/schema/drawing_centre_mark_tests.rs
crates/engine/tests/unit/schema/drawing_tests.rs
crates/engine/tests/unit/schema/drawing_view_tests.rs
crates/engine/tests/unit/schema/file_tests.rs
crates/engine/tests/unit/schema/insert_mesh_tests.rs
crates/engine/tests/unit/schema/interference_tests.rs
crates/engine/tests/unit/schema/joints_tests.rs
crates/engine/tests/unit/schema/libraries_tests.rs
crates/engine/tests/unit/schema/parts_tests.rs
crates/engine/tests/unit/schema/render_camera_tests.rs
crates/engine/tests/unit/schema/render_jobs_tests.rs
crates/engine/tests/unit/schema/save_tests.rs
crates/engine/tests/unit/schema/split_tests.rs
crates/engine/tests/unit/schema/surface_midsurface_tests.rs
crates/engine/tests/unit/schema/surface_tests.rs
crates/engine/tests/unit/schema/view_navigation_tests.rs
crates/engine/tests/unit/split_face_tests.rs
crates/engine/tests/unit/view_bounds_tests.rs
```

#### Other engine test Rust sources

**Added (0)**

None.

**Removed (0)**

None.

**Modified (4)**

```text
crates/engine/tests/shell_opening_regressions.rs
crates/engine/tests/shell_regressions.rs
crates/engine/tests/step_export_regressions.rs
crates/engine/tests/step_merge_regressions.rs
```

#### Sketch crate Rust sources

**Added (2)**

```text
crates/sketch/src/island_cache_drag_tests.rs
crates/sketch/src/offset_copy.rs
```

**Removed (0)**

None.

**Modified (27)**

```text
crates/sketch/src/carried.rs
crates/sketch/src/circle_edge_tests.rs
crates/sketch/src/dims.rs
crates/sketch/src/font_tests.rs
crates/sketch/src/fonts.rs
crates/sketch/src/fonts/fallback.rs
crates/sketch/src/lib.rs
crates/sketch/src/link.rs
crates/sketch/src/link_identity_tests.rs
crates/sketch/src/link_rebuild.rs
crates/sketch/src/link_side_tests.rs
crates/sketch/src/loci.rs
crates/sketch/src/model.rs
crates/sketch/src/offset.rs
crates/sketch/src/offset_topology.rs
crates/sketch/src/paper_text.rs
crates/sketch/src/paper_text_tests.rs
crates/sketch/src/pattern.rs
crates/sketch/src/profiles.rs
crates/sketch/src/profiling.rs
crates/sketch/src/solver.rs
crates/sketch/src/tests.rs
crates/sketch/src/text.rs
crates/sketch/src/thin.rs
crates/sketch/src/thin_tests.rs
crates/sketch/src/wire_solve.rs
crates/sketch/src/wire_solve_tests.rs
```

#### Kernel cases (all files)

**Added (0)**

None.

**Removed (0)**

None.

**Modified (12)**

```text
tests/kernel-cases/EXEMPT
tests/kernel-cases/PATHS-ALL
tests/kernel-cases/README.md
tests/kernel-cases/assemblies/cov-occurrence-align-side-face-onto-a-top-face/expected.json
tests/kernel-cases/fillets/1668-fillet-outer-top-edge-of-thin-wall-r7-past-inside-corner/expected.json
tests/kernel-cases/fillets/190-fillet-disc-rim-past-its-2mm-wall/expected.json
tests/kernel-cases/fillets/every-hole-top-rim-r12-past-plate-bottom/expected.json
tests/kernel-cases/history/cov-config-activate-a-row-that-fails-refused/expected.json
tests/kernel-cases/history/cov-config-activate-a-row-that-fails-refused/recipe.json
tests/kernel-cases/inspect/cov-center-of-mass-refuses-an-unknown-body/expected.json
tests/kernel-cases/solids/cov-align-bottom-face-onto-top-face/expected.json
tests/kernel-cases/solids/cov-align-side-face-turns-onto-top-face/expected.json
```

Next content pass: enumerate test functions, generated/macro cases and assertion locators at both pins; account for referenced case manifests and fixtures. An inline test was already inspected in target `drag_scope.rs`; therefore filename-only filtering is demonstrably insufficient. This checkpoint does not replace the original command-level evidence, does not certify coverage, and does not qualify 0.65.0.

## First assertion-level target delta witnesses

Target test bodies inspected at the 0.65.0 pin; these are source assertions, not a local execution or CBPF acceptance result. The new registration slices and changed existing test file are distinguished. The original 377-ID assessment remains at the 0.61.0 pin.

| Command / variant | Target test evidence | Expected behavior and delta disposition |
| --- | --- | --- |
| `model.select`: normal, furthest, area, feature, adjacency, edge type/axis | [model_select_tests.rs:45–105](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select_tests.rs#L45-L105) | Top of 100×60×8 plate selected by normal and reach has same persistent name, area 6000, z=8; four X edges length 100, top/end adjacency yields one Y edge length 60. New registered query, not merely a renamed pick command. |
| `model.select`: zero/one/many and topology split | [model_select_tests.rs:107–152](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select_tests.rs#L107-L152) | Slot splits top: two top pieces area 2700 each, two distinct names; mode one refuses and names both. Slot floor selected by source feature area 600. Empty set allowed in all mode, refused in one mode. Invalid normal/type/range/body/reference fail. Candidate common selector/cardinality contract, not one special method per filter. |
| `model.select`: ownership, persistence, units and equivalent geometry | [model_select_tests.rs:154–195](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select_tests.rs#L154-L195), [214–278](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select_tests.rs#L214-L278) | Mirror copy has disjoint face names and own reach; body rename preserves names; display inches do not change mm/mm² results. Cylinder from different construction paths yields same analytic reach; chamfer side/top and cross-body ties asserted. Compare with existing CBPF semantic selectors; further parameter replay and downstream application witnesses remain open. |
| `file.export_face_dxf`: planar geometry, frame, output | [face_dxf_tests.rs:56–128](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf_tests.rs#L56-L128), [131–146](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf_tests.rs#L131-L146) | 40×30 plate with hole radius 3; bottom handedness, upright side, exact R5 arcs and transformed component face dimensions; returned text equals file and units mm; no design mutation. New registered export operation; route within output capability, not a modeling feature or replacement for sheet flat patterns. |
| `file.export_face_dxf`: refusal | [face_dxf_tests.rs:149–199](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf_tests.rs#L149-L199) | Edge/corner ambiguity refused, rounded coordinate tolerated; surface refused until stitched solid; curved face, mesh and off-body point refused without output file. Preserve these specific backend restrictions at this pin, not a generic prohibition on all surface exports. |
| `solid.pattern.path`: spacing measured along path versus straight chord | [0.61.0 existing test](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L668); [0.65.0 patterns_tests.rs:2482–2530](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L2482-L2530) | Target tests add `spacing_measured` (zero occurrences in the old test file, six in target). On radius 20, step 10 uses chord angle 2 asin(10/40) rather than arc angle 10/20; both orientation modes tested. Seven copies from 2.5 along open half-circle fit by arc distance but chord variant refuses past end. New test/variant lead for R01/P4, not a new pattern family. Old implementation and schema still require exact comparison before declaring absence in 0.61.0. |
| `solid.pattern.path`: straight spacing with 3D path orientation | [patterns_tests.rs:2535–2572](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L2535-L2572) | Planar XZ path gives analytic placement/rotation, nonplanar path with path orientation is refused in this witness; negative straight distance refused with Flip guidance. This is a bounded witnessed variant, not evidence that all signed pattern spacing must be refused in every domain. |

These findings feed existing R/P rows; no parallel architecture workstream, new numbered step, runtime upgrade or approved public API change is implied. The target selection query is especially relevant to the reference/ownership/cardinality review because the command returns explicit matches instead of assuming unique geometric identity. The next comparison must examine existing CBPF selectors and the exact 0.61/0.65 schema/handler deltas before proposing a public contract.


## Registration declaration reconciliation at target pin

Compared the 150 old `::COMMANDS` registration lines in [cmd/mod.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/mod.rs) with the 154 target lines; four new registered slices, none removed. The original source ledger contains 151 slices (including the separately recorded CAM slice) and 1134 declarations. Recursive tree SHA comparison identified 90 changed historical slice files, 61 unchanged. For all 90 changed files, extracted target first arguments of `CommandSpec::new` and `planned!`, resolving local string constants, then compared unique IDs against the original pinned ledger. The one imported constant, `drawing_scene::CMD`, resolves to `drawing.scene` in [drawing_scene.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/drawing_scene.rs); it is not a removal. The remaining 89 changed files resolved directly. No old ID removal was detected. This is a source declaration count, not a runtime registry measurement.

| Changed existing slice | Added declarations |
| --- | --- |
| [plugin](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/plugin.rs) | `plugin.last_failure` |
| [frame_end_plate](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/frame_end_plate.rs) | `frame.end_plate.split` |
| [weld](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/weld.rs) | `weld.edit` |
| [config](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/config.rs) | `config.rebuild_all` |
| [libraries](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/libraries.rs) | `library.create`, `library.entry.add`, `library.entry.copy`, `library.entry.edit`, `library.entry.list`, `library.entry.remove`, `library.places.add`, `library.places.list`, `library.places.refresh`, `library.places.remove`, `library.places.set` |
| [view_navigation](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/view_navigation.rs) | `view.level` |
| [drawing_ui](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_ui.rs) | `drawing.centre_line` |

| New registered slice | Declarations |
| --- | --- |
| [drag_scope](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drag_scope.rs) | `assembly.drag_scope` |
| [model_select](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select.rs) | `model.select` |
| [face_dxf](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf.rs) | `file.export_face_dxf` |
| [drawing_centre_circle](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs) | `drawing.center_circle.add`, `drawing.center_circle.edit`, `drawing.center_circle.inspect`, `drawing.center_circle.remove`, `drawing.center_marks.from_holes` |

17 additions to existing slices plus 8 in new slices, yielding an inferred 1159 declarations under the original extraction scope (1134 + 25), with 155 slices. Distinguish the changed command implementation from a changed command name: for example `solid.pattern.path` retains its ID but gains the spacing variant discussed above. Functional assessment of the 25 additions, alias and dynamic registration checks, changed schemas/test functions, and exact 0.65 runtime registration/qualification remain open. No original 0.61 audit row or accepted scope is deleted or replaced.


### Initial routing of the 25 added declarations

A registration is not itself a modeling capability. The additional declaration `drawing.centre_line` is explicitly a `planned!` UI declaration, not a new working headless command. The first disposition below distinguishes model state, validation/query, documentation, and host/external persistence; none of these classifications is an approved scope exclusion.

| Added ID(s) | Target evidence | Functional disposition |
| --- | --- | --- |
| `plugin.last_failure` | [plugin.rs:336–339](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/plugin.rs#L336-L339) | Caller-local failure state, null outside plugin or absent failure. Diagnostics/host; lifecycle tests still needed. |
| `frame.end_plate.split` | [frame_end_plate.rs:38–42](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/frame_end_plate.rs#L38-L42), [658ff](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/frame_end_plate.rs#L658) | Model mutation: split a subset of numbered connector ends, new mark and copied type, renamed plates, report invalidated dependent features. Functional frame ownership and reference preservation candidate; assertion pass still required. |
| `weld.edit` | [weld.rs:29–31](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/weld.rs#L29-L31), [294ff](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/weld.rs#L294) | Atomic bulk metadata editing, generated symbols follow settings while explicit symbol stays. Distinguish model geometry from manufacturing/documentation metadata. |
| `config.rebuild_all` | [config.rs:832ff](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/config.rs#L832), [2264–2275](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/config.rs#L2264-L2275) | Scratch rebuild every configuration, retain per-row diagnostics, no design mutation; inline assertions verify failure clearing and renewed failure count. Candidate configuration validation capability, not a new configuration authoring operation. |
| `library.places.list/add/remove/set/refresh` (5 IDs) | [libraries.rs:49–68](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/libraries.rs#L49-L68) | External resource location management; app applies echoed changes. List is cached/no file read, removal leaves files, refresh can limit changed places. Host versus deterministic source acquisition must be distinguished. |
| `library.create` | [libraries.rs:69–72](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/libraries.rs#L69-L72) | Create external library folder, read-only refusal. External persistence, not geometry. |
| `library.entry.list/add/edit/remove/copy` (5 IDs) | [libraries.rs:73–92](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/libraries.rs#L73-L92) | Exact IDs/revisions, physical material or appearance definitions, stable ID on edit with revision change, optimistic revision conflict, non-destructive removal, copy new identity. Relevant reproducible material/appearance source policy; library file management separate from assignment. |
| `view.level` | [view_navigation.rs:395–397](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/view_navigation.rs#L395-L397), [1405–1407](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/view_navigation.rs#L1405-L1407) | Display orientation only; no undo, invalid arguments refused. |
| `drawing.centre_line` | [drawing_ui.rs:85](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_ui.rs#L85) | Planned UI entry, not evidence of executable headless geometry. |
| `assembly.drag_scope` | [drag_scope.rs:18–26](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drag_scope.rs#L18-L26) | Session drag scope choice; command echoes scope and does not change model. Separate interactive selection/kinematic solving from host menu. |
| `model.select` | Prior assertion witnesses above | Model query/semantic reference and cardinality candidate; strong relevance to existing selectors. |
| `file.export_face_dxf` | Prior assertion witnesses above | Planar geometry export; explicit reference ambiguity and output restrictions. |
| `drawing.center_circle.add/edit/inspect/remove` (4 IDs) | [drawing_centre_circle.rs:30–56](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs#L30-L56) | Associative paper-space circle through actual face-on hole rims, no best fit; exact persistent view/edge references, edit overshoot, inspect status, remove. Drawing metadata and model reference contract. |
| `drawing.center_marks.from_holes` | [drawing_centre_circle.rs:57–62](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs#L57-L62), [117–160](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs#L117-L160) | Input cardinality determines result type: one mark; two marks plus line; >=3 circle; validate references before adding, reject duplicate holes. Exact result cardinality applies to documentation too. |

This table accounts for all 25 additions (14 grouped or individual rows). Handler/description-only entries still need target test/fixture evidence, and all need a scope decision. It does not turn the 377 original modeling candidate IDs into 402 automatically.


### Recheck measured 0.61.0 quantity counterexamples in the 0.65.0 source

The separate [functional reconciliation](solidcraft-input-matrix-reconciliation-s178.md), sections 30–35, records actual 0.61.0 research #1107, run 49643257105: 27 focused CAD cases, 20 pass and 7 fail. This is not a target-engine execution.

| Observed original-runtime behavior | 0.65.0 source inspection |
| --- | --- |
| Ordinary signed rectangular spacing supports body, applied effect, sketch and linked occurrence; all 12 pass. | No target capability conclusion beyond the source-delta review; signed rectangular replay must be requalified if the target engine is adopted. |
| Applied omission survives retirement/recreation; sketch construction suppression is lost when the slot is recreated (both spacing signs). | [Retirement](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/sketch/src/pattern.rs#L345-L352) still removes retired instance geometry and [copying](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/sketch/src/pattern.rs#L803-L815) still takes construction state from the seed. No fix demonstrated by the target source. |
| Circular count one succeeds for body expression and sketch literal but fails for sketch expression. | [Command](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/sketch_pattern.rs#L146-L158) still invokes the special expression validator, and [circular_quantity](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/sketch/src/pattern.rs#L254-L262) still imposes count >=2. General numeric count path remains separate. |
| Solid source ceiling is 10,000, sketch ceiling 500; CBPF public limit 500. | [Solid maximum constant](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/doc/src/eval.rs#L23510-L23513) remains 10,000. No expanded-count qualification or API amendment authorized. |

Upgrading alone must not be presented as a resolution of the original functional inconsistencies. Keep direct command evidence, accepted CBPF contract and target source inference separate.

## Pattern test-content delta — exact ordinary test inventory

The original 0.61.0 and target 0.65.0 sources were read at the two pinned
revisions above. In these three files, every literal `#[test]` marker was
matched to its following named function and complete body (including the
two indented Combine tests). Count unique function names, then compare
exact function text, ignoring relocation. This is a bounded test-source
inventory, not an execution or a complete upstream assertion diff.
Changes to helpers, fixtures, macros or callers can affect unchanged
function bodies and remain a separate check.

| Source file | Original | Target | Added | Removed | Changed retained | Unchanged retained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `crates/engine/src/cmd/patterns_tests.rs` | 254 | 319 | 67 | 2 | 5 | 247 |
| `crates/engine/src/cmd/sketch_pattern_tests.rs` | 38 | 39 | 1 | 0 | 0 | 38 |
| `crates/engine/src/refresh_pattern_tests.rs` | 7 | 7 | 0 | 0 | 0 | 7 |
| **Total** | 299 | 365 | 68 | 2 | 5 | 292 |

### Behavior-level witnesses and implications

| Target test or source | Independent assertion or contract | Existing audit consequence |
| --- | --- | --- |
| [Path schema](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/schema/features.rs#L2044-L2053), [field](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/schema/features.rs#L2133-L2135), [format v92](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/doc/src/format/v92/path-pattern-straight-spacing.rs) | The target explicitly distinguishes `along_path` (default) and `straight`. Neither the 0.61.0 features schema nor its companion features_more schema has this field. The format note documents stored `straight_spacing: true` and the earlier release ignoring it. The radius-20, spacing-10 and open-end assertions above therefore exercise a new distance role. | P4 / R4: do not overload existing signed travel or change the default. A future upgrade and capability decision must distinguish arc length from chord and preserve saved behavior. |
| [Sketch count-one spacing](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/sketch_pattern_tests.rs#L1222-L1266) | A rectangular row initially spaced by the named parameter `pitch` loses its generated dimension at count one, then restores its parameter expression on return to four; editing pitch to 12 yields x = 12, 24, 36. A driven spacing of 12 also survives parameter count 4→1→4, retaining its driven status and restoring the same three stations. | R4: count-one is a valid original-only state; distinguish authored distance, generated dimension identity and measured driven spacing. This is separate from the observed loss of a retired curve's construction flag and from circular expression count-one. Do not infer either is fixed. |
| [Joined new body + cut](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L3879-L3934) | Circular repetition of a post and slot, named or implicit target, root or moved component: joined body retains all four cut face groups (23 faces), correct independent analytic volume and closed valid solids; separate bodies with named target retain their own slot (8 faces on original post). | R1/R2/R5: distinguish each copied body's material effect from the original receiver, and joined versus separated outputs. A generic repeated-cut whitelist is not sufficient. |
| [Multi-body extrusion + named face offset](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5742-L5763) | Two original 40×40×10 boxes; offset only one named body by 3. After a second row placement, there are exactly four bodies; sorted volumes 16000, 16000, 17200, 17200 mm³. | R2/R5: repeated multi-result producer and per-member modifier binding. No aggregate or first-result substitution; qualify distinct member identity as well as volume. |
| [Combine exact placement](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10805-L10837) | Two linked placements of a component, each with two bodies. Choose either placement's target and tool; join gives 18000 mm³, cut 6000 mm³, untouched placement retains 8000 and 12000 mm³. Keep-tools case retains the selected tool too. Assert world x minima and volumes together. | R1/R2/R3: exact material operands and exact physical placement identity are separate from definition identity. Do not implement as first occurrence or global name fallback. |
| [Later placement seed and recursive row](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11094-L11166), [format v92](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/doc/src/format/v92/pattern-seed-placements.rs) | A later root placement is the saved seed; its copy is 104 mm along x. Driving the joint by 50 moves the plate, second placement and copy by 50 but leaves first placement fixed; reopen preserves the seed and position. Recursive row produces two further copies, each with the second seed's one degree of freedom, and follows the second seed rather than the grounded first. Older models without `seeds` keep first-placement behavior. | R3/R5: distinguish definition-based repetition, exact occurrence-based repetition and a pattern of a pattern. S178 shared placement methods are not evidence of this later-placement composition. Joint solving remains separate from static placement scope. |
 
All of these are source assertions at the target revision. Only the
earlier 0.61.0 research runs have executed against the pinned CBPF runtime.
The remaining new/changed test bodies below are queued for detailed
behavior and CBPF assertion comparison. The following exact locators
prevent a changed test from being missed just because its command ID
already existed.

### Exact changed-test queue

#### `crates/engine/src/cmd/patterns_tests.rs`

| Test function | Delta | Locator |
| --- | --- | --- |
| `a_mirror_of_bodies_leaves_out_a_body_whose_feature_is_suppressed` | Added | [Target L50](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L50) |
| `a_joined_mirror_refuses_a_suppressed_source_and_a_deleted_one_is_built_again` | Added | [Target L99](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L99) |
| `a_mirror_meets_its_body_about_a_plane_beside_a_parameter_in_the_designs_unit` | Added | [Target L240](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L240) |
| `a_skipped_member_of_a_profile_split_by_a_line_names_the_remedy` | Added | [Target L627](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L627) |
| `a_pattern_along_the_edges_of_a_moved_and_turned_part_follows_them_where_they_are_shown` | Added | [Target L886](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L886) |
| `a_sweep_from_the_root_along_a_moved_parts_edges_takes_its_profile_from_that_part_where_it_is_shown` | Added | [Target L937](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L937) |
| `a_pipe_and_a_sweep_along_a_moved_parts_edges_saved_by_0_62_are_made_again_on_open` | Added | [Target L968](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L968) |
| `deleting_a_patterned_component_takes_its_pattern_and_later_patterns_still_place` | Added | [Target L1564](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1564) |
| `a_saved_pattern_of_a_gone_component_does_not_stop_later_patterns` | Added | [Target L1583](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1583) |
| `an_old_pattern_of_three_with_a_gone_component_keeps_the_other_copies` | Added | [Target L1648](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1648) |
| `an_old_pattern_of_two_with_a_gone_component_keeps_the_other_copy` | Added | [Target L1655](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1655) |
| `an_old_pattern_of_four_with_a_gone_component_keeps_the_other_copies` | Added | [Target L1661](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1661) |
| `deleting_one_of_two_patterned_components_keeps_the_pattern_of_the_other` | Added | [Target L1668](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1668) |
| `path_pattern_straight_spacing_spaces_the_copies_by_the_chord` | Added | [Target L2482](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L2482) |
| `path_pattern_straight_spacing_refuses_copies_past_an_open_path_end` | Added | [Target L2510](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L2510) |
| `path_pattern_straight_spacing_turns_in_the_path_plane_and_refuses_what_it_cannot_space` | Added | [Target L2535](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L2535) |
| `a_joined_pattern_of_a_new_body_and_a_later_cut_keeps_the_original_cut` | Added | [Target L3879](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L3879) |
| `a_joined_pattern_cuts_a_new_body_copy_only_where_it_fills_the_original_cut` | Added | [Target L3944](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L3944) |
| `a_joined_pattern_of_overlapping_new_bodies_cuts_each_copy_by_its_own_named_cut` | Added | [Target L3982](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L3982) |
| `a_joined_pattern_of_a_new_body_and_two_named_cuts_keeps_both_original_cuts` | Added | [Target L4008](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L4008) |
| `a_joined_pattern_of_a_new_body_and_a_later_cut_leaves_a_key_in_the_cut` | Added | [Target L4038](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L4038) |
| `pattern_and_mirror_of_named_body_offset_face_and_draft_edit_each_copied_body` | Added | [Target L5546](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5546) |
| `pattern_of_named_body_delete_face_edits_each_copied_body` | Added | [Target L5576](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5576) |
| `pattern_of_chained_fillet_and_named_body_face_edit_finds_staged_copy` | Added | [Target L5624](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5624) |
| `pattern_of_boss_and_named_body_offset_face_without_copying_base_keeps_base` | Added | [Target L5667](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5667) |
| `pattern_of_moved_component_named_body_offset_face_and_draft` | Added | [Target L5687](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5687) |
| `pattern_of_multi_body_extrude_and_named_body_offset_face_edits_only_matching_copy` | Added | [Target L5742](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5742) |
| `pattern_with_skipped_instance_and_named_body_offset_face` | Added | [Target L5768](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5768) |
| `pattern_of_named_body_fillet_and_chamfer_on_touching_bodies_blends_only_named_copy` | Added | [Target L5790](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5790) |
| `pattern_of_cylinder_and_named_body_thread_threads_each_copy` | Added | [Target L5820](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5820) |
| `pattern_of_multi_body_extrude_excluding_named_member_keeps_original_body_fallback` | Added | [Target L5868](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5868) |
| `pattern_of_move_copy_and_named_body_offset_face_does_not_double_offset` | Added | [Target L5901](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5901) |
| `pattern_from_root_of_one_cylinder_and_plural_thread_groups_by_component` | Added | [Target L5920](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L5920) |
| `pattern_and_mirror_of_a_delete_face_delete_and_heal_the_copied_faces` | Added | [Target L6195](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6195) |
| `pattern_of_a_delete_face_follows_its_faces_after_an_edit` | Added | [Target L6218](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6218) |
| `mirror_and_circular_pattern_of_a_delete_face_and_a_stitch_sew_the_copied_surfaces_in` | Added | [Target L6286](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6286) |
| `pattern_of_a_box_with_a_stitched_cap_sews_the_copy_into_the_copied_box` | Added | [Target L6316](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6316) |
| `copies_of_a_stitch_sew_into_its_result_not_a_later_body_of_a_sewn_name` | Added | [Target L6346](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6346) |
| `pattern_markers_of_a_stitch_that_named_its_result_mark_that_result` | Added | [Target L6393](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6393) |
| `mirror_and_pattern_of_a_surface_loft_or_a_boundary_surface_copy_its_sheet` | Added | [Target L6489](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6489) |
| `a_stitch_onto_a_copied_sheet_sews_into_that_copy` | Added | [Target L6530](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6530) |
| `mirror_of_a_surface_whose_sheet_is_gone_still_makes_the_copy` | Added | [Target L6553](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6553) |
| `pattern_markers_of_a_surface_loft_or_a_boundary_surface_mark_each_sheet` | Added | [Target L6570](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6570) |
| `mirror_and_pattern_still_refuse_the_other_surface_features` | Added | [Target L6584](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6584) |
| `a_tapped_hole_that_removes_nothing_says_so_and_threads_the_bore_there_is` | Added | [Target L6685](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6685) |
| `a_multi_spot_tapped_hole_threads_a_short_wall_with_a_warning` | Added | [Target L6709](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6709) |
| `a_body_pattern_redefined_to_components_stays_in_the_timeline` | Added | [Target L8652](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L8652) |
| `feature_pattern_copies_are_named_after_the_body_they_copy` | Added | [Target L9718](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L9718) |
| `feature_pattern_copies_of_an_unnamed_body_stay_counted` | Added | [Target L9737](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L9737) |
| `renaming_a_feature_pattern_copy_keeps_the_seed_numbering` | Added | [Target L9748](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L9748) |
| `feature_pattern_copies_name_the_body_each_tool_built_after_a_removal` | Added | [Target L9766](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L9766) |
| `feature_pattern_copies_skip_taken_names_and_leave_other_naming_alone` | Added | [Target L9785](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L9785) |
| `combine_takes_both_bodies_from_the_placement_named` | Added | [Target L10805](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10805) |
| `rectangular_pattern_of_a_joined_boss_chamfers_every_copy_in_either_pick_order` | Added | [Target L10841](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10841) |
| `a_pattern_given_components_and_occurrences_is_refused_not_copied_from_the_first_placement` | Added | [Target L10947](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10947) |
| `rectangular_feature_pattern_preserves_parameter_driven_extrusion_length` | Added | [Target L10987](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10987) |
| `sixteen_external_grip_flutes_complete_with_the_expected_volume` | Added | [Target L11016](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11016) |
| `a_pattern_of_a_later_placement_is_a_feature_whose_copy_follows_it` | Added | [Target L11094](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11094) |
| `a_pattern_of_a_pattern_of_a_later_placement_follows_that_placement_in_the_joint_solve` | Added | [Target L11131](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11131) |
| `a_pattern_saved_without_seeds_opens_and_places_its_copies_as_before` | Added | [Target L11169](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11169) |
| `deleting_the_placement_a_pattern_copies_takes_it_out_of_the_pattern` | Added | [Target L11194](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11194) |
| `combining_the_placement_a_pattern_copies_takes_it_out_of_the_pattern` | Added | [Target L11236](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11236) |
| `deleting_the_last_placement_of_a_patterned_part_deletes_the_part` | Added | [Target L11283](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11283) |
| `deleting_a_seed_with_its_copy_picked_too_deletes_both_and_reports_the_copies_joints` | Added | [Target L11312](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11312) |
| `redefining_a_seeded_pattern_to_drop_another_part_keeps_its_seed_and_follows_it` | Added | [Target L11357](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11357) |
| `copies_of_a_sheet_in_a_moved_component_land_where_it_is_shown` | Added | [Target L11421](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11421) |
| `copies_of_a_closed_surface_loft_stay_surface_bodies` | Added | [Target L11493](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L11493) |
| `a_tapped_hole_that_removes_nothing_says_when_its_thread_is_skipped` | Removed by name; replacement review required | [Original L5162](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5162) |
| `a_multi_spot_tapped_hole_counts_the_spots_whose_thread_is_skipped` | Removed by name; replacement review required | [Original L5184](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5184) |
| `a_root_pattern_recuts_the_source_component_after_its_plate_grows` | Changed body | [Original L256](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L256) / [Target L361](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L361) |
| `an_inactive_pattern_does_not_drive_an_active_joints_reported_value` | Changed body | [Original L1362](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1362) / [Target L1770](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L1770) |
| `copies_of_a_tapped_hole_are_threaded` | Changed body | [Original L5107](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5107) / [Target L6630](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L6630) |
| `a_body_pattern_redefined_to_picked_placements_says_why_it_is_refused` | Changed body | [Original L7123](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L7123) / [Target L8687](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L8687) |
| `a_pattern_of_a_first_placement_is_a_feature_whose_copy_follows_its_seed` | Changed body | [Original L9138](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L9138) / [Target L10869](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/patterns_tests.rs#L10869) |

#### `crates/engine/src/cmd/sketch_pattern_tests.rs`

| Test function | Delta | Locator |
| --- | --- | --- |
| `a_count_of_one_keeps_the_spacings_expression_and_a_driven_spacing` | Added | [Target L1222](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/sketch_pattern_tests.rs#L1222) |

The queue is not an accepted scope exclusion or a new roadmap. Continue with
the exact changed test bodies and shared helper/fixture impact, then
reconcile the current CBPF source and independent acceptance evidence.
No new CAD run, runtime upgrade, product contract change or milestone
allocation is claimed here.
