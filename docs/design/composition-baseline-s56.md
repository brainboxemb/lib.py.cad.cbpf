# S56 composition evidence baseline for S58

Status: verified retrospective inventory, not a new CI gate. Source a19f64cadac20eaa687d1d0094aa9c4fb2308638, permanent dev qualification 47054287284, SolidCraft 0.53.0. All listed test case IDs were checked against published build/dev step0056/tests/backend.xml (299 cases, no failures for listed IDs) and scoped to their source assertions. A passing expected-rejection test is not a supported geometry operation. Mitcad raw feasibility is separate, not public adapter coverage.

| Case | Exact test (relative to step0056) | Evidence disposition | Scope / limit |
| --- | --- | --- | --- |
| plate-fillet-hole-pattern | `tests/backend/test_consumer_plate_native.py::test_consumer_plate_native` | native_geometry_and_saved_edits | Exact Plate, 7 mm parameters, actual receiver, four bores, native feature pattern, thickness and spacing edits |
| bracket-adjacent-edge-hole | `tests/backend/test_consumer_bracket_native.py::test_consumer_bracket_native` | native_geometry_and_saved_edits | XZ contour extrusion, Edges.between, fillet, two inferred through holes; length/width/thickness/bore edits |
| embedded-plate | `tests/backend/test_embedded_plate_native.py::test_native_plate_through_embedded_callback` | native_geometry_and_saved_edits | Real CLI-backed callback; not WIT/GUI host qualification |
| same-owner-box-on | `tests/backend/test_native_placement_probe.py::test_public_native_attachment_preserves_symbolic_dependencies` | native_geometry_and_saved_edits | TOP/BOTTOM Box, two retained bodies, symbolic height and offset |
| actual-face-after-cut | `tests/backend/test_faces_native.py::test_native_faces[cut]` | native_reference | Component-cardinal TOP after cut; not arbitrary local composite datum |
| actual-face-after-rotate | `tests/backend/test_faces_native.py::test_native_faces[rotated]` | native_reference | Component-cardinal TOP after rotation |
| missing-sphere-plane | `tests/backend/test_faces_native.py::test_native_faces[sphere]` | expected_rejection | FACE_NOT_FOUND |
| ambiguous-stepped-plane | `tests/backend/test_faces_native.py::test_native_faces[step]` | expected_rejection | AMBIGUOUS_FACE |
| absolute-hole-symbolic | `tests/backend/test_hole_inferred_direction_native.py::test_symbolic_absolute_entry_keeps_native_expression_after_reopen` | native_geometry_and_saved_edits | Exact actual plane, symbolic point and height, through-all native |
| absolute-hole-edge-reject | `tests/backend/test_hole_inferred_direction_native.py::test_undefined_or_ambiguous_native_normal_fails_closed[entry1]` | expected_rejection | Initial execution boundary guard, not later independent CAD edits |
| absolute-hole-corner-reject | `tests/backend/test_hole_inferred_direction_native.py::test_undefined_or_ambiguous_native_normal_fails_closed[entry2]` | expected_rejection | Initial execution boundary guard |
| split-cut | `tests/backend/test_independent_bodies.py::test_native_boolean_cardinality[split_cut]` | native_geometry_and_reopen | Two closed output solids; downstream multi-body selection not qualified |
| empty-intersection | `tests/backend/test_independent_bodies.py::test_native_boolean_cardinality[empty_intersection]` | expected_rejection | SolidCraft BACKEND_COMMAND_FAILED for empty intersection; not positive empty-body support |
| linked-copy | `tests/backend/test_body_copy_native.py::test_native_copy_retains_one_source_history_and_independent_geometry` | native_geometry | Native source retained, separate copy |
| named-edge-after-cut | `tests/backend/test_named_contour_native.py::test_named_material_history[cut]` | native_geometry | Preserved exact surviving extrusion edge |
| named-edge-removed | `tests/backend/test_named_contour_native.py::test_removed_vertex_fails_closed` | expected_rejection | Removed authored vertex fails explicitly |
| named-edge-edit | `tests/backend/test_named_contour_native.py::test_public_named_edge_reopens_and_follows_width` | native_geometry_and_saved_edits | Actual native named edge follows width |
| feature-pattern-edit | `tests/backend/test_shape_patterns_native.py::test_shape_pattern[feature]` | native_geometry_and_saved_edits | Count and hole centers after save/reopen |
| rail-mixed-patterns | `tests/backend/test_mounting_rail_native.py::test_mounting_rail_length_drives_all_openings` | native_geometry_and_saved_edits | Length drives round and two slot types, counts/centers/volume |
| attached-extrusion-upstream | `tests/backend/test_face_extrusion_native.py::test_native_supported_sketch[upstream_edit-23497.345175425635]` | native_geometry_and_saved_edits | Upstream extrusion edit moves face-attached sketch |

## Required next coverage / explicit gaps

- Production sample plate full chain with boss and attached cut: not yet qualified as one sequence. Use actual pinned production source, independent analytic volume/bounds and inside/outside boss checks.
- General composite local datum and attach/align: not established by same-owner Box on TOP/BOTTOM.
- Native downstream operations on split/multi-body patterns: not established by successful terminal result-cardinality tests.
- Native inferred Hole entry guard is initial Forge execution only; independent CAD edits moving a point to an ambiguous boundary are not guarded.
- Actual WIT/Remote host: CLI-backed callback is not that host.
- Mitcad public same-authored model and shared selection policy: raw native proof only.
- Text2D and Shell: native feasibility separate; no public Forge support yet.

S58 proposed manifest should refer to exact canonical API operation IDs and executable test IDs; derive each backend's observed result from matching current-revision JUnit and artifacts. A missing, skipped, canceled or failed required node cannot be reported as observed. Do not copy this frozen retrospective table into current-step status flags. Keep the existing full active-step gate.
