# SolidCraft capability and object composition matrix — S140 baseline

Issue #947, 2026-12-12. Expanded source and composition review, not a completed parity assessment or a change to the public API.

## Purpose and evidence

Use SolidCraft's tested behavior as a systematic input to the CBPF implementation plan, not only consumer defects or the existing CBPF API. The S124/S95 production parity inventories compare SCPF; this review compares SolidCraft directly. A SolidCraft test does not automatically require a CBPF equivalent (for example, desktop UI selection or undo). Scope exclusions must be explicit, not silently counted as coverage.

- CBPF DEV source: [`e13ef0d45088fe1edb238e3d8f03b99a656af1f3`](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/e13ef0d45088fe1edb238e3d8f03b99a656af1f3) (S140 integrated, permanent verification and archive completed).
- SolidCraft 0.61.0 source: [`4779e45a4dc7e81bded1b43a708281fc55cd3988`](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988); CBPF ci.yml pins Docker v0.3.14 and engine 0.61.0.
- S140 exact candidate [primary run 48954499335](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48954499335) passed. This is not evidence that every combination below works.
- S140 permanent [primary run 48957414526](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48957414526) and [Extended run 48957767331](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48957767331) passed; snapshot `snapshot/step0140` has the same source tree as DEV.
- Input inventory: all 120 files named `*_tests.rs` under `crates/engine/src/cmd` read; 5819 ordinary test declarations. The static registry inventory has 1134 distinct command IDs from 151 slices, including planned placeholders. 661 command IDs have direct literal references in scanned test bodies (19790 command/test pairs). All 92 CBPF SolidCraft backend Python files were read; 96 command IDs have literal source leads and 14 additional IDs have reviewed dynamic construction leads. These are discovery counts, not a runtime coverage percentage. Other engine test locations and indirect/macro cases remain outside this extraction.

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
| O04 | Joint motion and limits | [revolute_hinge_turns_about_the_knuckle](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/joints_tests.rs) | Bounded persistent revolute joint attachment with fixed frames and limits; TEST-HINGE-NATIVE (two passed cases) | Partial | Compare other joint types, parameterized frames/chains and distinguish application simulation scope. |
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
| Feature pattern result as feature source | G | G | G | G | G |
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
| Feature group / pattern result | Nested repeat, mirror, selection of original vs copies, count edits | Group selection is restricted; prior pattern results are explicitly excluded by SPEC-SOLPAT-SOURCE. |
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

1. Use the completed scoped command/test inventory. Classify each upstream behavior as modeling target, application-only, deferred with reason, or unresolved. Map every relevant behavior to actual CBPF API and tests. Include commands with no test and CBPF features without an upstream equivalent.
2. Complete composition and ownership matrices first, especially R03–R11 and result cardinality. Use #946/#939/#752 as existing issue owners. Extract common obligations: exact receiver and source, ordered realization, copy membership, frame, stable topology, parameter replay, atomic failure. Review the intended public semantics before coding.
3. Establish independent minimal cases for each new behavior and representative combinations. Validate source/IR at cheap layers; execute SolidCraft only for geometric/engine evidence. Include saved parameter edits, reopen, exact geometry and invalid-case refusal. Consumer MFT remains a real integration case, not the only test.
4. Rank remaining modeling gaps by common authoring need, dependency, user impact and engine feasibility. Group implementation by coherent capability rather than a PR per consumer variant. Do not claim completeness while unresolved or unreviewed cells remain. Revisit matrix with each pinned SolidCraft upgrade.

No runtime infrastructure or source changes. The matrix belongs in existing planning/research documentation; public API/spec/verification records remain the contract authorities.

## 6. Detailed review records

- [Command comparison matrix — all 1134 discovered IDs](solidcraft-command-comparison-s140.md): scope-family proposal, upstream test links, CBPF source leads and unresolved review.
- [Behavior and OO composition review](solidcraft-composition-coverage-s140.md): 30 detailed scenarios mapped to 38 distinct CBPF TEST IDs, actual S140 execution evidence and proposed work packages.
- [SolidCraft command registry](solidcraft-command-registry-s140.md), [test-file inventory](solidcraft-command-test-inventory-s140.md), [command/test index](solidcraft-command-test-index-s140.md), and [CBPF source references](solidcraft-backend-command-references-s140.md): source extraction and provenance.

The command comparison contains 377 modeling-candidate IDs, 209 document/integration IDs, 61 inspection/verification IDs, 218 specialist/scope-review IDs, and 269 host/interactive IDs. These are family-level triage proposals. Classify individual behaviors before accepting or excluding them; do not assume one public CBPF operation per command. The primary OO obligations are common operation selection and composition, owner and frame consistency, result cardinality, topology identity, and parameter replay.


## 7. K01 follow-up — S147–S150 qualified subsets (2026-12-12)

The S140 baseline rows above are historical discovery, not current
capability status. The approved #959 plan inserted sketch relations
before cardinality/ownership. These are verified bounded internal
subsets; they do not imply public API parity. S147–S149 have permanent
primary evidence and exact accepted snapshots. S150 passed full Ready
[49001423837](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49001423837)
and merged via #971 at `4a75cb71c01d2b096219bd10681bd0fe6fa2713d`;
permanent primary [49002012452](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49002012452)
is separate and remains in progress at this review.

| Subset | CBPF measured or direct IR witness | Evidence and remaining boundary |
| --- | --- | --- |
| K01a Original curve, vertex, center and datum references | TEST-SKREF-IDENTITY, -CLOSED, -OPEN, -ROUND, -FOREIGN | S147 permanent 48987547239; exact original member only, no projected/generated reference. |
| K01b Line length and heading, circular radius/diameter | TEST-SKDIM-LINE-EDIT, -CIRCLE-EDIT | S148 permanent 48993678186; bounded seed types and standard planes. |
| K01c Signed arc sweep and radius | TEST-SKDIM-ARC-EDIT | S148 same-direction saved edits, both CW/CCW and minor/major arcs; arbitrary sign-crossing edit not qualified. |
| K01d Horizontal/vertical, parallel/perpendicular | TEST-SKREL-LINES, -POINT-ALIGNMENT, -RECTANGLE, -ARC-CENTER | S149 permanent 48997829465; straight-line pair and explicit point alignment only. |
| K01e Equal lines and circular size | TEST-SKREL-EQUAL-LINES, -ROUND | S149 measured line and circle families; no ellipse/spline or list-form parity. |
| K01f Explicit point coincidence and geometry-only solve | TEST-SKREL-COINCIDENT-CENTERS, -GEOMETRIC-ONLY, -POINT-MERGE-REFUSED, -CONFLICT | S149 exact protected-point/origin relations; free-point merges and incompatible values refused. |
| K01g Positive origin-relative X/Y dimensions | TEST-SKCOORD-LINE, -CROWN, -CROWN-IMPOSSIBLE | S150 Ready 49001423837; positive only, exact solved point identity and local side; restore/reopen/fresh construction verified. |
| K01h Connected line/arc and arc/arc tangency | TEST-SKARC-LINE-TANGENT, -ARC-TANGENT, -TANGENT-OPERANDS | S150 Ready; one exact authored shared joint, observed constraint pair and independent geometry; disconnected tangent curves out of scope. |
| K01i Point on line/arc/circle | TEST-SKARC-POINT-ON-LINE, -POINT-ON-ARC, -POINT-ON-CIRCLE, -POINT-CURVE | S150 Ready; exact distinct point/curve relation, not point coincidence or multi-constraint circle coincidence. |
| K01j Open related arcs and major sheet roll | S151 proposed witnesses A01–A10 and major return-curl case | Not implemented at this review. |
| K01k Public relation handles and transformations | Proposed owner-local authoring review in S151 design | Not approved spelling; preserve existing coordinate-driven modeling. |
| K01l Driven/measured dimensions, symmetry, midpoint, collinearity, ellipse axes, arbitrary signed coordinate and other solver families | Upstream sketch constraint and dimensioned tests | Separate scope/design review; no implied support from the above subsets. |

Upstream witnesses at the pinned 0.61.0 source include
[signed arc and typed radius/sweep tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_dimensioned_tests.rs#L75-L106),
[redundant dimension and tangent tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L125-L214),
[point-on-curve naming](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2648-L2660)
and [negative distance side semantics](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_constraints_tests.rs#L2789-L2842).
Do not equate SolidCraft's richer interactive authoring or list-form
constraints with this bounded CBPF internal contract. The 27 selected
S150 CAD cases and 678 complete Ready CAD cases are case counts, not
an upstream feature-coverage percentage.

Detailed design and remaining obligations:
[p2-sketch-relationships-and-arcs-s147.md](p2-sketch-relationships-and-arcs-s147.md)
and [p2-sketch-composition-association-s147.md](p2-sketch-composition-association-s147.md).


## 8. K01j — Related open three-point paths and sheet rolls

S151 #974 passed full Ready [49008150588](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49008150588)
on `4475fff2` and was policy-merged at `e6a5caf5`. Permanent
primary [49008713788](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49008713788)
is a separate publication/archiving obligation, not yet asserted
complete here. The full Ready gate passed 1706 unit, 479 source
integration, 539 tooling and 681 SolidCraft cases.

| Capability | CBPF evidence | Remaining limit |
| --- | --- | --- |
| Common open/closed three-point arc definition and validation | TEST-SKPATH-RELATED-OPEN, -INVALID-ARC, -SEED-REJECT | Open three-point arcs require explicit related numeric seeds; fixed-endpoint tangent serialization remains separate. |
| Exact open line/arc and arc/line continuation | TEST-SKPATH-OPEN-BIND, -OPEN-EDIT | Both CW and CCW, no implicit closing member, exact joint identity; arbitrary direction-crossing edits not qualified. |
| Major open tangent roll used by a sheet contour flange | TEST-SKPATH-MAJOR-ROLL | Two rolls, drawn radii 1.5 and 1.7 mm, signed sweeps -90 and -262 degrees. Exact curve list enters the sheet flange, not a solid extrusion. |
| Independent saved roll edits | TEST-SKPATH-MAJOR-ROLL | Nominal flat length 34.629645340 mm and volume 203.622314600 mm³; sweep -240 gives 34.111282552 mm and 200.574341407 mm³; radius 1.9 then gives 34.949040593 mm and 205.500358688 mm³. Inside radii and saved geometry checked. |

These witnesses close the bounded internal open-path/major-roll gap,
not all of public Path2D authoring or consumer migration #138.
No new public constructor, transformed related source, general
center-point arc, or open material-profile contract is claimed.
S152 design now identifies exact earlier sketch-source dependency,
separate projection-slot references, observed link/point/curve
membership, and measured construction-only consumption. See the
[S152 design review](p2-sketch-composition-association-s147.md#s152-implementation-review--exact-source-and-execution-dependency).


## 9. K01/K02 — S150–S152 acceptance and remaining authoring gap

The S140 rows and earlier observations above are historical. The
following exact accepted steps supersede their pending implementation
status, without changing the historical baseline.

| Step | Evidence | Bounded behavior |
| --- | --- | --- |
| S150 | Permanent 49002012452; snapshot/step0150 at 007ce7f4 | Positive local driving coordinates, connected tangency and point-on-curve; analytic revolved crown and independent edits. |
| S151 | Permanent 49008713788; Extended 49009421672; snapshot/step0151 at 42fa64ea | Common open/closed three-point arc definition, exact open continuation, actual sheet contour major roll. |
| S152 | Ready 49011180764; permanent 49012192913; Extended 49012801320; snapshot/step0152 at cba7af697 | Exact earlier independent extrusion source, original line/circle projection as linked construction geometry, receiving circle constraint or construction-only use. |

S152 accepted source `f59f9e06b117bb0621979529fc21b404261b9b04`
and snapshot `cba7af6978203d9fead77ed37e0854b2676244a9`
have identical tree `fd3074f0dde639acab396853bcbc0d80ce9cc5ee`.
Published step0152 evidence at `3c91eebfeadeec4f195f6433a3f1590c805f7c5a`
identifies that exact source and all five layers passed.

| K02 subset | CBPF evidence | Limit |
| --- | --- | --- |
| Separate projected reference intent | SPEC-SKPROJ-INTENT / VER-SKPROJ-INTENT | Original circle or straight contour member; no generated source or arbitrary frame. |
| Exact source binding and live link inspection | SPEC-SKPROJ-BIND / VER-SKPROJ-BIND | Earlier independently retained root, same unshifted standard plane; no occurrence projection. |
| Related target center on linked original curve | TEST-SKPROJ-EDIT (circle and line cases) | One receiving authored circle, one projected source in each measured case; no material projection. |
| Construction-only association | TEST-SKPROJ-CONSTRUCTION | Projected circle follows source diameter; independent material remains unchanged. |
| Integrated multiple links and independent extrusion/revolution | S153 candidate #979 | Test implementation in progress; no result asserted. |

Distinguish three states: neutral contract present, measured SolidCraft
behavior established for the exact bounded case, and public Python
authoring available. K01/K02 internal subsets have the first two states
but not the third. There is still no public general driving dimension,
constraint or projection API. #957 remains relevant to model authors;
the S150 crown witness is not a consumer migration. Related sketch
pattern/mirror, arbitrary transformed frames, generated and cross-owner
projections remain outside the established scope.

The [separate public authoring review](p2-sketch-composition-association-s147.md#public-authoring-review--separate-decision-after-internal-verification)
compares the pinned SCPF segment/horizontal/vertical/length calls,
owner-local member identity and explicit related seed intent. It is
a proposal, not an accepted public signature. Keep the approved P2
verification order and resolve the public contract by normal review
rather than calling every internal case available to model designers.


## 10. S161 reconciliation — resume architecture program

The maintainer redirected development at 19:34 UTC on 2026-12-13
to the general capability and object-composition program. S162
(#1024) is parked as a draft; no new milestone activated. S161
remains the accepted baseline, with exact permanent evidence and
archive. The original 1134-ID command inventory and 41 scenario
matrix remain the baseline, not a claim of full matching coverage.

The [updated composition evidence matrix](solidcraft-composition-coverage-s140.md#11-architecture-reconciliation-at-accepted-s161-2026-12-13)
reconciles P1, internal P2, S154 planned result roles, S155–S157 Draft,
and S158–S161 ordinary/applied patterned tools against the actual S161
verification report. The [updated P3 design](p2-result-cardinality-ownership-s145.md#15-s161-architecture-reconciliation-and-next-decision)
makes the key distinction: the fused ordinary-tool route retains
one receiver; it does not materialize or consume a general body set.
It records the remaining original obligations, the existing owner
boundaries, six re-read upstream functions, an ordered architecture
proposal and ten test-first cases for generic set binding/replay.
Do not start another cylinder or sphere variant simply because
a consumer or direct command probe suggests it. Consumer cases are
useful independent witnesses after a reviewed general design.
This is a targeted architectural reconciliation, not a new complete
rescan of the entire command registry or a claim that P3 is complete.
