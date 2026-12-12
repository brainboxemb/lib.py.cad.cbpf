# SolidCraft capability and object composition matrix — S140 baseline

Issue #947, 2026-12-12. First review, not a completed parity assessment or a change to the public API.

## Purpose and evidence

Use SolidCraft's tested behavior as a systematic input to the CBPF implementation plan, not only consumer defects or the existing CBPF API. The S124/S95 production parity inventories compare SCPF; this review compares SolidCraft directly. A SolidCraft test does not automatically require a CBPF equivalent (for example, desktop UI selection or undo). Scope exclusions must be explicit, not silently counted as coverage.

- CBPF DEV source: [`e13ef0d45088fe1edb238e3d8f03b99a656af1f3`](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/e13ef0d45088fe1edb238e3d8f03b99a656af1f3) (S140 integrated; permanent verification was still running when this review began).
- SolidCraft 0.61.0 source: [`4779e45a4dc7e81bded1b43a708281fc55cd3988`](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988); CBPF ci.yml pins Docker v0.3.14 and engine 0.61.0.
- S140 exact candidate [primary run 48954499335](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48954499335) passed. This is not evidence that every combination below works.
- Input inventory: 120 files named `*_tests.rs` under `crates/engine/src/cmd`, untruncated source tree. 17 files read and 2220 ordinary Rust `#[test]` function names extracted. Macro-generated, parameterized, inline and tests outside this directory are not counted. Test names were screened; not every assertion or command definition was read. The full command registry and other engine test locations still need inventory.

Status: **Partial** = a documented bounded CBPF operation exists but not the complete upstream behavior; **Gap** = a missing or explicitly unsupported public contract identified in the inspected source/API; **Unverified** = candidate relationship, exact coverage not yet established; **Scope review** = decide relevance. A later **Verified** status requires exact matching CBPF behavior and observed evidence, not just a matching name. No new CAD runs were executed for this review.

## 1. Behavior matrix (initial 41 scenarios)

| ID | Behavior | Upstream test witness (function in linked file) | Current CBPF contract / evidence lead | Status | Implementation / verification question |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Body pattern: linear / grid / circular / path | [patterns_of_bodies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Four Shape pattern APIs; body copies; terminal result restrictions | Partial | Check reusable multi-body outputs, source names, copy material, suppression. |
| R02 | Applied cuts / holes in four patterns | [patterns_of_a_blind_hole_drill_every_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | S139 pattern APIs; direct and composed cut tests | Partial | Map hole placements, split targets, depth modes and cross-owner combinations. |
| R03 | Immediate fillet/chamfer as feature source | [circular_pattern_of_a_groove_and_its_fillet_rounds_every_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | S139 four modes; test_modifier_modes_saved_edits | Partial | Map connected edges, variants, additive targets and group dependencies. |
| R04 | Group of applied operations in timeline order | [pattern_of_features_picked_in_any_order_copies_them_in_timeline_order](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | S139 sequence of distinct same-body single-feature sources | Partial | Distinguish logical multi-command source from a list of single-command sources. |
| R05 | Pattern of pattern / mirror of pattern | [patterns_and_mirrors_of_patterns_and_mirrors](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | No documented recursive feature-group contract | Gap | Explicit original/copy membership, nesting, names and parameter replay; #946. |
| R06 | Feature mirror: cut + dependent modifier | [mirror_of_a_boss_and_a_cut_from_its_face_makes_both_copies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Shape.mirror reflects the entire body, not applied operations | Gap | Reuse exact applied-operation selection; same receiver; #946. Test slot + chamfer separately. |
| R07 | Mirrored modifier in rotated component | [a_mirrored_round_in_a_turned_and_lifted_part_rounds_the_image_of_its_edge](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | No receiver-level feature mirror | Gap | Owner-local/world frame behavior and semantic edge identity. |
| R08 | Recursive mirrored modifiers | [a_mirror_of_a_mirrored_round_in_a_turned_part_rounds_the_image_of_its_copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | No recursive feature mirror contract | Gap | Do not repeat original unintentionally; copy lineage. |
| R09 | Additive feature group incl. join + later cut | [a_pattern_of_a_join_and_a_later_cut_keeps_the_original_cut](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | S139 additive restriction; rectangular cases only | Partial | Check four pattern modes, combined targets and timeline order. |
| R10 | Boss and rib pattern/mirror | [patterns_and_mirrors_of_a_rib](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Boss pattern explicitly excluded; no public rib operation in modeling API inventory | Gap | Classify rib scope; no new API until design review. |
| R11 | Pattern omission / count edits / identity | [rectangular_skip_stays_on_the_same_hole_when_the_second_direction_shrinks](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | S139 initial feature positions; body/sheet omission excluded | Partial | Source/profile-specific omission, dormant slots, rename, undo and copy identity. |
| R12 | Grid spacing, extent, list | [rectangular_pattern_spacing_list_saves_reopens_and_follows_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Spacing-based CBPF feature patterns | Partial | Extent/list, reference-driven spacing, signed directions and edit behavior. |
| R13 | Circular custom axis origin | [circular_axis_origin_expressions_follow_their_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | CBPF circular axis through owner origin | Gap | Compare existing AxisLine / construction-axis semantics before API proposal. |
| R14 | Path orientation, open path, edge guide | [path_pattern_orientation_follows_the_path](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Closed untransformed sketch path; fixed copy orientation | Partial | Open path, body edge guide, start point and orientation modes. |
| R15 | Component and occurrence patterns | [component_pattern_follows_its_count_parameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | No dedicated component pattern in public modeling API inventory | Gap | Verify component contracts; distinguish linked occurrences from independent copies. |
| R16 | Body material and appearance inheritance | [nested_pattern_and_mirror_copies_inherit_seed_material_recursively](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Material and appearance APIs exist; recursive copy behavior not established | Unverified | Map per-copy override and seed edits. |
| R17 | Sheet fold pattern / mirror | [mirror_sheet_fold_makes_symmetric_bends_and_unfolds](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | Sheet operations exist; S139 sheet omission excluded | Unverified | Fold replication, panel identity, flat pattern; do not infer general support. |
| R18 | Associative sketch patterns and mirror | [mirror_and_both_patterns_keep_selected_line_chains_driven_by_the_source](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs) | Sketch linear/grid/circular/mirror; initial curve membership | Partial | Compare dynamic source edits and chain membership; preserve documented mirror copy semantics. |
| R19 | Sketch pattern extent/list | [rectangular_spacing_extent_and_list_place_copies_by_their_gaps](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs) | Grid pitch only in CBPF rectangular sketch contract | Gap | Evaluate shared distance modes with feature patterns. |
| R20 | Sketch pattern result identity after edit | [pattern_edits_retain_surviving_ids_and_work_after_undo_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs) | Sketch grid suppression loses recreated construction status; initial sets | Partial | Compare feature-pattern persistence; document consistent intended differences. |
| E01 | One/two-sided/symmetric finite extrusion | [symmetric_extrude_total_distance_is_centered_and_follows_parameters](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs) | Signed scalar, Direction.BOTH, fixed tuple bounds | Partial | Symbolic independent side distances and extent variants. |
| E02 | Through-all and mixed extents | [through_all_on_either_side_with_a_distance_on_the_other](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs) | Through-all attached subtractive tool; no combined side modes in public contract | Partial | Separate reach, target and signed direction semantics. |
| E03 | Extrude to next / object | [extrude_to_next_follows_the_body_it_ends_on](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs) | No general to-next/target-face extent in inspected Sketch.extrude contract | Gap | Target movement, two-side extents and copied features. |
| E04 | General disconnected extrusion | [separated_profile_cut_preserves_participants_and_removes_only_consumed_bodies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs) | Bounded detached multi-region cuts; S140 independent text exception | Partial | Compare general disconnected solids and split/consumed targets; result cardinality contract. |
| E05 | Text move/copy/style/path | [text_on_a_path_follows_its_curve_when_the_curve_moves](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_text_move_tests.rs) | S140 one ASCII text, one-sided finite; terminal result | Partial | Text style, path and downstream multi-body use; classify interactive-only variants separately. |
| E06 | Emboss/deboss curved surfaces | [emboss_text_wraps_round_a_whole_tube_outside_and_in_its_bore](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs) | No emboss public modeling operation in inventory; planar text join/cut is not equivalent | Gap | Determine relevance and exact target selection. |
| E07 | Loft from face and associative joins | [a_flat_body_face_is_a_loft_section_and_the_loft_follows_it](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs) | Loft API exists | Unverified | Map section types, connected join/cut and owner frames against actual contract. |
| M01 | Connected rounds / tangent chain | [three_rounds_at_one_box_corner_have_the_analytic_volume](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs) | Shape.fillet constant radius, semantic/point picks, tangent_chain | Partial | Verify connected intersections, edge identities, refusal and reopen. |
| M02 | Variable / G2 fillet and replay | [g2_fillet_survives_edit_undo_and_reopen](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs) | Constant-radius fillet only in public record | Gap | Classify per-edge and variable radius, curvature style, parameter edits. |
| M03 | Chamfer unequal setbacks / flip | [redefining_a_blend_replaces_persistent_edge_selection_and_survives_resize](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs) | Shape.chamfer supports distance2; flip=True explicitly unsupported | Partial | Locate precise upstream chamfer flip and asymmetry tests; this upstream witness is general blend replay. |
| O01 | Move/copy in placed component | [a_body_copy_keeps_its_placed_position_in_another_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs) | Body copy/move/rotate exist | Unverified | Map cross-owner placement, copy vs replace, explicit origin and transform matrix. |
| O02 | Independent component copy / history | [generated_feature_parameter_dependencies_are_independent](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs) | Component copy API exists | Unverified | Independent parameters, feature identities and nested ownership. |
| O03 | Linked occurrence placement | [instance_authoring_at_second_placement_keeps_definition_shared](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs) | Occurrence copy/attach/move/rotate APIs exist | Unverified | Definition vs occurrence ownership; transformed/nested frames and shared edits. |
| O04 | Joint motion and limits | [revolute_hinge_turns_about_the_knuckle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs) | Static component/occurrence placement APIs; no equivalent joint-motion modeling contract identified | Scope review | Decide intended CBPF motion support vs SolidCraft application functionality. |
| S01 | Sheet base/folds/physical cut | [pockets_survive_forming_away_from_bends_and_refuse_bend_overlap_atomically](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs) | Sheet feature APIs present; bounded tests | Unverified | Per-operation physical semantics, formed/flat topology, edits and atomic refusal. |
| K01 | Sketch constraints and dimensions | [redundant_dimensions_are_refused_driven_ones_measure](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs) | Declarative sketch geometry; no general constraint API identified | Scope review | Separate necessary associative modeling constraints from interactive editor parity. |
| K02 | Associative projection / face support | [sketch_on_face_projects_its_edges_and_follows_edits](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs) | Face-attached sketches and named references exist | Unverified | Map projected geometry, generated topology, moved owners; #752. |
| P01 | Parameters, units, dependencies | [unit_errors_and_cycles_are_refused](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs) | Parameter, num, cadmath and saved edit support | Unverified | Check unit categories, cycles, rename, expression dependencies and configuration. |
| D01 | Drawing view and linked projection | [standard_views_are_laid_out_together_in_the_drawings_projection](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs) | Drawing view API exists | Unverified | Map view kinds, scale, links, updates and export; separate interactive layout. |
| D02 | Drawing dimension topology | [a_radial_dimension_reads_where_a_countersink_meets_its_bore](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs) | Drawing linear/radial/dimension APIs exist | Unverified | Map exact pick semantics and associative geometry edits. |
| H01 | Rebuild / rename / suppress / atomic refusal | [failed_or_non_feature_redefinitions_leave_session_and_history_intact](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs) | Named operations and feature_suppress_when exist | Unverified | Separate authored replay guarantees from application timeline editing scope. |

The witness column identifies an actual upstream test name; it is a starting point for reading its assertions, not a proof of all the behaviors in the row. The same row can expand into several testable cases. Preserve upstream test identity and pin when adding detailed rows. Map existing CBPF specification/TEST IDs and exact run artifacts before marking Verified.

## 2. Source × repeat-operation matrix

Read the public records `api/modeling/features/shape-{linear,rectangular,circular,path}-pattern.yml`, `api/modeling/transformations/mirror.yml`, `api/modeling/sketch/{mirror,rectangular-pattern}.yml`. This is a source contract map, not an assertion that all possible inputs run successfully.

| Source or result | Linear | Rectangular | Circular | Path | Mirror |
| --- | --- | --- | --- | --- | --- |
| Sketch geometry | B | B | B | — | B |
| Sketch pattern result | B | B | B | — | B |
| Single solid (body operation) | B | B | B | B | B |
| Applied hole / cut | B | B | B | B | G |
| Applied join | G* | B* | G* | G* | G |
| Applied fillet / chamfer | B | B | B | B | G |
| Applied same-body single-feature group | B | B | B | B | G |
| Group with multi-command logical source | G | G | G | G | G |
| Feature pattern result as feature source | ? | ? | ? | ? | G |
| Feature mirror result as feature source | G | G | G | G | G |
| Independent multi-body text result | G | G | G | G | G |
| Sheet fold feature | ? | ? | ? | ? | ? |
| Component definition / occurrence | ? | ? | ? | ? | ? |

B = bounded documented support; G = missing/explicitly excluded contract; ? = inspect exact implementation/evidence; — = no such sketch-level operation in the inventory, scope not decided. *Direct additive joins outside documented rectangular cases and Boss patterns are excluded; do not read G* as an assertion that every possible additive seed fails. Body mirror replaces the source; sketch mirror keeps the original and returns reflected curves only; applied feature mirror has no public contract. Suppression semantics differ: feature copies preserve omitted positions after shrink/restore; sketch grid suppression is construction geometry and recreated instances lose that status. The intended differences need explicit design review, not automatic unification.

## 3. Result × downstream operation audit

| Result | Downstream contract to establish | Initial finding |
| --- | --- | --- |
| Single body / modified body | Cut, join, intersect, modifier, select, repeat, transform, copy, material | Shape returns a common handle. Operation-specific eligibility still restricts composition. |
| Applied operation | Exact identity, owning receiver, select generated topology, replay, repeat/mirror | Existing Operand protocol and applied history support some uses; mirror is separate body operation. |
| Feature group / pattern result | Nested repeat, mirror, selection of original vs copies, count edits | Group selection is restricted; nested semantics not established. |
| Multiple separate bodies | Select members, modify each or group, transform, material, boolean, pattern | Independent text returns a Shape but the public record prohibits treating it as a single-body operand or assigning body material/name. General collection behavior is not established. |
| Sketch geometry / pattern | Select, mirror, repeat, extrude/revolve/loft | Distinguish initial source membership, generated copies, selected material regions and open paths. |
| Sheet body / fold | Same-body continuation, fold group replay, flat output | Audit sheet-specific validity and generated edges, do not assume normal body semantics. |
| Component / occurrence | Copy (independent vs linked), transform, attach, repeat, reference in assembly | Preserve distinction between geometry, definition and placement; ownership/frame evidence required. |

## 4. Object model findings

Source: [Shape facade](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/frontend/bodies/shape.py), especially `mirror`, `_pattern_source`, `_resolve_pattern_source`, `_apply_operand`.

1. The common Shape handle and Operand protocol are already useful abstractions. `_apply_operand` validates an ordered receiver chain, ownership and atomic registration; do not replace this with a new per-feature dispatch architecture without evidence.
2. `mirror` constructs BodyMirrorIR and registers a replacement body. `_pattern_source` instead resolves applied sources against receiver history, with distinct source offsets and pattern eligibility. Thus these operations do not currently share the same applied-feature selection contract. The missing feature mirror is a design/coverage gap, not just missing syntax.
3. `_resolve_pattern_source` calls `resolve_applied(..., eligible=is_pattern_source)`. A generic facade does not guarantee that each operation result is eligible for another operation. Audit neutral eligibility and backend lowering together. A simple change to a predicate cannot establish SolidCraft realization.
4. S140 text uses the same Shape return type but different cardinality and a terminal result. A valid method on Shape may not be valid for every Shape value. Explicitly define result capabilities and errors before deciding whether distinct types, protocols or internal descriptors are needed. Do not equate inheritance with object-oriented consistency.
5. The required invariant is composability of valid results with valid operations, with predictable rejection of physically or semantically invalid combinations. Shared ownership, identity, topology references and edit behavior matter more than moving files. Coordinate #784 and #809; no new class hierarchy is approved here.

## 5. Implementation planning and completion gates

Proposed sequence, not a numbered milestone change:

1. Finish command and test inventory. Classify each upstream behavior as modeling target, application-only, deferred with reason, or unresolved. Map every relevant behavior to actual CBPF API and tests. Include commands with no test and CBPF features without an upstream equivalent.
2. Complete composition and ownership matrices first, especially R03–R11 and result cardinality. Use #946/#939/#752 as existing issue owners. Extract common obligations: exact receiver and source, ordered realization, copy membership, frame, stable topology, parameter replay, atomic failure. Review the intended public semantics before coding.
3. Establish independent minimal cases for each new behavior and representative combinations. Validate source/IR at cheap layers; execute SolidCraft only for geometric/engine evidence. Include saved parameter edits, reopen, exact geometry and invalid-case refusal. Consumer MFT remains a real integration case, not the only test.
4. Rank remaining modeling gaps by common authoring need, dependency, user impact and engine feasibility. Group implementation by coherent capability rather than a PR per consumer variant. Do not claim completeness while unresolved or unreviewed cells remain. Revisit matrix with each pinned SolidCraft upgrade.

No runtime infrastructure or source changes. The matrix belongs in existing planning/research documentation; public API/spec/verification records remain the contract authorities.

## 6. Upstream command test-file inventory

The following inventory is complete only for the stated file-name/path filter. The counts are extracted ordinary test function names, not executed tests or mapped behaviors.

| File | Extracted test names | Review |
| --- | ---: | --- |
| [board_import_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/board_import_tests.rs) | — | Not reviewed |
| [body_face_at_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/body_face_at_tests.rs) | — | Not reviewed |
| [bom_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/bom_tests.rs) | — | Not reviewed |
| [clearance_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/clearance_tests.rs) | — | Not reviewed |
| [compare_picture_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_picture_tests.rs) | — | Not reviewed |
| [compare_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/compare_tests.rs) | — | Not reviewed |
| [component_clone_assembly_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_assembly_tests.rs) | — | Not reviewed |
| [component_clone_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs) | 44 | Names extracted; partial behavioral review |
| [component_drag_perf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_drag_perf_tests.rs) | — | Not reviewed |
| [component_link_materials_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_materials_tests.rs) | — | Not reviewed |
| [component_link_reads_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_reads_tests.rs) | — | Not reviewed |
| [component_link_tree_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_link_tree_tests.rs) | — | Not reviewed |
| [component_properties_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_properties_tests.rs) | — | Not reviewed |
| [component_relink_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_relink_tests.rs) | — | Not reviewed |
| [component_transfer_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_transfer_tests.rs) | — | Not reviewed |
| [contact_sweep_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/contact_sweep_tests.rs) | — | Not reviewed |
| [drawing_balloon_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_balloon_tests.rs) | — | Not reviewed |
| [drawing_break_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_break_tests.rs) | — | Not reviewed |
| [drawing_centre_mark_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_centre_mark_tests.rs) | — | Not reviewed |
| [drawing_check_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_check_tests.rs) | — | Not reviewed |
| [drawing_dimension_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_dimension_tests.rs) | 131 | Names extracted; partial behavioral review |
| [drawing_export_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_export_tests.rs) | — | Not reviewed |
| [drawing_gdt_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_gdt_tests.rs) | — | Not reviewed |
| [drawing_hardware_callout_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_hardware_callout_tests.rs) | — | Not reviewed |
| [drawing_image_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_image_tests.rs) | — | Not reviewed |
| [drawing_model_dimensions_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_model_dimensions_tests.rs) | — | Not reviewed |
| [drawing_note_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_note_tests.rs) | — | Not reviewed |
| [drawing_revision_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_revision_tests.rs) | — | Not reviewed |
| [drawing_sheet_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_sheet_tests.rs) | — | Not reviewed |
| [drawing_symbol_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_symbol_tests.rs) | — | Not reviewed |
| [drawing_table_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_table_tests.rs) | — | Not reviewed |
| [drawing_template_import_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_template_import_tests.rs) | — | Not reviewed |
| [drawing_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_tests.rs) | — | Not reviewed |
| [drawing_view_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/drawing_view_tests.rs) | 227 | Names extracted; partial behavioral review |
| [edit_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/edit_tests.rs) | 146 | Names extracted; partial behavioral review |
| [extrude_convention_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs) | 24 | Names extracted; partial behavioral review |
| [face_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/face_tests.rs) | — | Not reviewed |
| [features_more_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs) | 242 | Names extracted; partial behavioral review |
| [fillet_connected_rounds_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs) | 23 | Names extracted; partial behavioral review |
| [frame_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/frame_tests.rs) | — | Not reviewed |
| [interference_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/interference_tests.rs) | — | Not reviewed |
| [join_pieces_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/join_pieces_tests.rs) | — | Not reviewed |
| [joint_edge_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joint_edge_tests.rs) | — | Not reviewed |
| [joint_frames_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joint_frames_tests.rs) | — | Not reviewed |
| [joints_apply_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_apply_tests.rs) | — | Not reviewed |
| [joints_as_built_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_as_built_tests.rs) | — | Not reviewed |
| [joints_cam_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_cam_tests.rs) | — | Not reviewed |
| [joints_coupling_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_coupling_tests.rs) | — | Not reviewed |
| [joints_exprs_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_exprs_tests.rs) | — | Not reviewed |
| [joints_face_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_face_tests.rs) | — | Not reviewed |
| [joints_keep_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_keep_tests.rs) | — | Not reviewed |
| [joints_point_x_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_point_x_tests.rs) | — | Not reviewed |
| [joints_reach_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_reach_tests.rs) | — | Not reviewed |
| [joints_relations_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_relations_tests.rs) | — | Not reviewed |
| [joints_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs) | 198 | Names extracted; partial behavioral review |
| [joints_turn_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_turn_tests.rs) | — | Not reviewed |
| [libraries_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/libraries_tests.rs) | — | Not reviewed |
| [markups_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/markups_tests.rs) | — | Not reviewed |
| [mass_properties_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mass_properties_tests.rs) | — | Not reviewed |
| [mesh_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mesh_tests.rs) | — | Not reviewed |
| [mjcf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mjcf_tests.rs) | — | Not reviewed |
| [mode_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/mode_tests.rs) | — | Not reviewed |
| [motion_analysis_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_analysis_tests.rs) | — | Not reviewed |
| [motion_collide_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_collide_tests.rs) | — | Not reviewed |
| [motion_limits_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_limits_tests.rs) | — | Not reviewed |
| [motion_load_case_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_load_case_tests.rs) | — | Not reviewed |
| [motion_simulate_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_simulate_tests.rs) | — | Not reviewed |
| [motion_sweep_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_sweep_tests.rs) | — | Not reviewed |
| [motion_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/motion_tests.rs) | — | Not reviewed |
| [move_in_sketch_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/move_in_sketch_tests.rs) | — | Not reviewed |
| [occurrence_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs) | 133 | Names extracted; partial behavioral review |
| [parameters_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs) | 76 | Names extracted; partial behavioral review |
| [parts_hole_scene_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parts_hole_scene_tests.rs) | — | Not reviewed |
| [patterns_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs) | 254 | Names extracted; partial behavioral review |
| [pulleys_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/pulleys_tests.rs) | — | Not reviewed |
| [render/job_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/job_tests.rs) | — | Not reviewed |
| [render/library_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/library_tests.rs) | — | Not reviewed |
| [render/settings_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/settings_tests.rs) | — | Not reviewed |
| [render/studio_presets_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/render/studio_presets_tests.rs) | — | Not reviewed |
| [robot_links_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/robot_links_tests.rs) | — | Not reviewed |
| [scan_align_overlap_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/scan_align_overlap_tests.rs) | — | Not reviewed |
| [script_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/script_tests.rs) | — | Not reviewed |
| [shaft_spline_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/shaft_spline_tests.rs) | — | Not reviewed |
| [sheet_convert_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_convert_tests.rs) | — | Not reviewed |
| [sheet_dxf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_dxf_tests.rs) | — | Not reviewed |
| [sheet_recognize_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_recognize_tests.rs) | — | Not reviewed |
| [sheet_surface_bead_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_bead_tests.rs) | — | Not reviewed |
| [sheet_surface_convert_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_convert_tests.rs) | — | Not reviewed |
| [sheet_surface_cut_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_surface_cut_tests.rs) | — | Not reviewed |
| [sheet_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs) | 337 | Names extracted; partial behavioral review |
| [sketch_3d_frame_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_3d_frame_tests.rs) | — | Not reviewed |
| [sketch_canvas_outline_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_canvas_outline_tests.rs) | — | Not reviewed |
| [sketch_clipboard_paste_perf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_clipboard_paste_perf_tests.rs) | — | Not reviewed |
| [sketch_constraints_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs) | 143 | Names extracted; partial behavioral review |
| [sketch_corner_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_corner_tests.rs) | — | Not reviewed |
| [sketch_dimensioned_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_dimensioned_tests.rs) | — | Not reviewed |
| [sketch_drag_live_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_drag_live_tests.rs) | — | Not reviewed |
| [sketch_equation_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_equation_tests.rs) | — | Not reviewed |
| [sketch_face_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_face_tests.rs) | — | Not reviewed |
| [sketch_infinite_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_infinite_tests.rs) | — | Not reviewed |
| [sketch_inspect_min_radius_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_inspect_min_radius_tests.rs) | — | Not reviewed |
| [sketch_link_manage_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_link_manage_tests.rs) | — | Not reviewed |
| [sketch_merge_lines_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_merge_lines_tests.rs) | — | Not reviewed |
| [sketch_modify_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_modify_tests.rs) | — | Not reviewed |
| [sketch_pattern_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs) | 38 | Names extracted; partial behavioral review |
| [sketch_project_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs) | 155 | Names extracted; partial behavioral review |
| [sketch_robust_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_robust_tests.rs) | — | Not reviewed |
| [sketch_selection_lookup_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_selection_lookup_tests.rs) | — | Not reviewed |
| [sketch_text_move_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_text_move_tests.rs) | 14 | Names extracted; partial behavioral review |
| [sketch_trim_dry_run_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_trim_dry_run_tests.rs) | — | Not reviewed |
| [sketch_ux_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_ux_tests.rs) | — | Not reviewed |
| [solid_move_copy_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs) | 35 | Names extracted; partial behavioral review |
| [surface_analysis_thickness_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/surface_analysis_thickness_tests.rs) | — | Not reviewed |
| [surface_boundary_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/surface_boundary_tests.rs) | — | Not reviewed |
| [sweep_clearance_pose_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sweep_clearance_pose_tests.rs) | — | Not reviewed |
| [urdf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/urdf_tests.rs) | — | Not reviewed |
| [view_dxf_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/view_dxf_tests.rs) | — | Not reviewed |
| [weld_export_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/weld_export_tests.rs) | — | Not reviewed |
| [weld_import_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/weld_import_tests.rs) | — | Not reviewed |
| [where_used_tests.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/where_used_tests.rs) | — | Not reviewed |
