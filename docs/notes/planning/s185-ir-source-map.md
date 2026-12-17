# S185 — Neutral IR source map

Exact source revision: `9ab38308679b22fe7dd3f905c479422940eff812`. Annex of the [R6 source ownership inventory](s185-source-ownership-inventory.md).

All 52 Python modules under ir were fetched at this exact revision, covering 10,845 source lines, 122 lexical top-level class declarations and 172 lexical top-level function declarations. These are declarations and stated module responsibilities, not completed method-level acceptance.

## Reviewed architecture paths

| Responsibility | Actual source owner | Review result |
| --- | --- | --- |
| Solid operation and material identity | operations/history.py; operations/origin.py; shape.py | Common OperationIR and history now exist. ShapeIR still houses twenty classes and mixes result, reference, placement and operation responsibilities. PrimitiveIR is still a concrete union despite PrimitiveGeometryIR. |
| Solid creation | extrude.py; loft.py; revolve.py; sheet_metal.py | Original profile/axis/plane operands remain on their producing operations. The standalone AxisLineIR in revolve.py and ToObjectIR in extrude.py are reference values; review neutral reference/extent ownership before moving. |
| Sketch owner and copy operations | sketch.py; sketch_pattern.py; sketch_dimensions.py; sketch_reference.py | At this mapped revision SketchOperationIR is still a union. The subsequent candidate replaces it with an abstract operation and exact owner-local source resolution. Do not equate sketch operations with a solid receiver chain. |
| Planar expressions | primitives2d/profile.py; operations/profile.py; primitives2d/* | ProfileIR is an existing ABC, but the sketch entity union restricts collection contents. Separate valid entity membership from independent planar Boolean and Move expressions. |
| Component and occurrence ownership | component.py; assembly_placement.py; pose.py | Component owns local definitions and actions; material ownership uses common restrictions. Owner chronology and serialization still switch across action families. Pose and symbolic datum placement have distinct calculations. |
| Parameters, quantities and configuration | scalar.py; parameter*.py; dimensions.py; coordinates.py; pattern_quantities.py; automatic_patterns.py; configuration.py | Existing shared scalar and quantity semantics are retained. Automatic pattern configuration is a model-level policy with concrete family dependencies; review neutral eligibility separately from engine support. |
| Final model and presentation | model.py; drawing.py; exploded_view.py; presentation.py | ModelIR owns final roots and associated metadata, not operation execution. Drawing, exploded view and material remain distinct from authored material history. |

## Module and declared class map

| Module | Lines | Declared responsibility | Top-level classes | Top-level functions |
| --- | ---: | --- | --- | --- |
| `__init__.py` | 82 | Backend-independent model intent. | — | — |
| `assembly_placement.py` | 178 | Deterministic authored datum placement, without native handles or a solver. | — | `resolve_relative`, `validate_relative_snapshot`, `_owner_poses`, `_world_datum`, `_local_datum`, `_basis`, `_transpose`, `_euler`, `_invalid` |
| `automatic_patterns.py` | 135 | Resolve an opted-in linear row to the existing exclusive cut switch. | — | `automatic_pattern_configuration` |
| `component.py` | 799 | Backend-neutral component definition with independent local solids. | `ComponentIR`, `OccurrenceIR`, `OccurrencePatternIR`, `OccurrenceDatum`, `RelativePlacementIR`, `PlacementIR`, `JointIR` | `joint_frame`, `occurrence_label`, `definition_of`, `label_of`, `validate_owner`, `owner_dict`, `material_ownership`, `_shape_role_dict`, `_bind_role_payload`, `_contains_joint`, `_identity_index`, `_invalid_occurrence_pattern`, `_invalid_datum` |
| `configuration.py` | 389 | Neutral document configuration, independent of geometry execution. | `DriveIR`, `SuppressionSwitchIR`, `ConfigurationIR` | `local_features`, `feature_paths`, `column_key`, `valid_name`, `validate_value`, `invalid_configuration`, `_component_box_targets`, `_switch_dict`, `_nominal_columns`, `_sheet_switch_path` |
| `construction_plane.py` | 134 | Backend-neutral reusable owner-local plane intent and exact reflection. | `ConstructionPlaneIR` | `_multiply`, `_difference`, `_trig` |
| `coordinates.py` | 152 | Neutral scalar coordinate validation shared by authored geometry. | — | `coordinate`, `scalar_coordinates`, `scalar_rotation_angles`, `add_xyz`, `negate_xyz`, `subtract_xyz`, `scale_xyz`, `project_xyz`, `rotate_xyz`, `rotate_relative_point`, `rotate_vector`, `_factor` |
| `dimensions.py` | 43 | Shared validation for literal primitive dimensions. | — | `positive_dimension`, `positive_scalar_dimension`, `literal_dimension`, `dimension_dict` |
| `drawing.py` | 426 | Neutral drawing presentation values and final-design occurrence intent. | `DrawingView`, `DrawingNote`, `DrawingRevision`, `DrawingDimension`, `DrawingIR` | `invalid_drawing`, `_value_dict`, `_text`, `_number`, `_xy`, `_xyz`, `_unique` |
| `exploded_view.py` | 132 | Document-level exploded presentation intent, without native identities. | `ExplodedMoveIR`, `ExplodedViewIR` | `invalid_exploded`, `occurrence_paths`, `validate_exploded_views` |
| `extrude.py` | 411 | Backend-neutral extrusion and independently authored extent. | `ToObjectIR`, `ExtrudeIR(OperationIR)` | `_side_dict`, `_finite_scalar`, `_finite`, `_invalid`, `_invalid_taper`, `_unsupported_side_datum` |
| `loft.py` | 77 | Neutral ordered two-section loft intent. | `LoftIR(OperationIR)` | `_invalid` |
| `model.py` | 122 | Backend-neutral model root. | `ModelIR` | — |
| `operations/__init__.py` | 1 | Neutral contracts for authored body operations. | — | — |
| `operations/history.py` | 506 | Backend-neutral authored operation relationships. | `Relation(str, Enum)`, `Continuity(str, Enum)`, `SourceContinuity(Enum)`, `MaterialUse(Enum)`, `RestrictedMaterial(Enum)`, `Lineage`, `OperandReference`, `OperandCollection`, `OperationIR(ABC)`, `OperationCollection` | `lineage_of`, `restricted_origin`, `restricted_material`, `receiver_history`, `material_dependencies`, `material_closure`, `operation_matches`, `is_material_application`, `is_applied_repeat`, `is_pattern_source`, `resolve_applied`, `history_offset`, `at_history_offset`, `operation_offsets`, `resolve_operation_refs`, `can_name`, `can_suppress`, `legacy_pattern_history`, `_invalid` |
| `operations/origin.py` | 34 | Authored origin semantics shared by body operations. | `AuthoredOriginIR(OperationIR, ABC)`, `SourceOperationIR(AuthoredOriginIR)` | — |
| `operations/profile.py` | 55 | Authored planar Boolean and translation operations. | `Boolean2DIR(ProfileIR)`, `ProfileMoveIR(ProfileIR)` | — |
| `parameter.py` | 141 | Backend-neutral named scalar declarations. | `ParameterIR(ScalarIR)`, `DimensionedLiteralIR(ScalarIR)` | `parameter_references`, `unit_role`, `unit_from_name`, `same_scalar_expression` |
| `parameter_edits.py` | 98 | Ordered, backend-neutral edits after valid native construction. | `ParameterEditIR` | `resolve_parameter_edits`, `invalid_edit`, `_evaluate_parameters` |
| `parameter_units.py` | 254 | Resolve scalar declaration units and dependencies at typed use sites. | — | `resolve_parameters`, `operand_units`, `function_units`, `_geometry_scalars`, `_unit_hint`, `_contextual_ratio`, `_unit_error` |
| `pattern_quantities.py` | 233 | Original-inclusive pattern quantities independent of geometry ownership. | — | `pattern_scalar`, `pattern_count`, `pattern_counts`, `linear_pitch`, `axis_multipliers`, `linear_row`, `validate_grid_indices`, `grid_origin_index`, `physical_reversal` |
| `pose.py` | 51 | Rigid occurrence pose calculation in parent coordinates. | `Pose` | — |
| `presentation.py` | 51 | Immutable neutral physical material and display color values. | `MaterialIR` | `rgb_color`, `_invalid` |
| `primitives2d/__init__.py` | 1 | Backend-neutral two-dimensional primitive intent. | — | — |
| `primitives2d/circle.py` | 30 | Authored circle profile. | `Circle2DIR(ProfileIR)` | — |
| `primitives2d/contour.py` | 165 | Ordered contours, vertices and exact segments. | `ContourVertexIR`, `LineSegmentIR`, `ArcThroughSegmentIR`, `ContourIR(ProfileIR)` | — |
| `primitives2d/ellipse.py` | 35 | Authored ellipse profile. | `Ellipse2DIR(ProfileIR)` | — |
| `primitives2d/open_chain.py` | 78 | Ordered open sketch intent, deliberately distinct from closed profiles. | `TangentArcSegmentIR`, `OpenChainIR` | — |
| `primitives2d/profile.py` | 68 | Neutral planar profile interface and shared coordinate invariants. | `ProfileIR(ABC)` | `numeric_point`, `validate_position`, `validate_arc_points`, `validate_label`, `invalid_contour` |
| `primitives2d/rectangle.py` | 35 | Authored rectangle profile. | `Rectangle2DIR(ProfileIR)` | — |
| `primitives2d/regular_polygon.py` | 45 | Authored regular polygon profile. | `RegularPolygon2DIR(ProfileIR)` | — |
| `primitives2d/rounded_rectangle.py` | 39 | Authored rounded rectangle profile. | `RoundedRectangle2DIR(ProfileIR)` | — |
| `primitives2d/slot.py` | 155 | Straight and curved slot intent and initial geometric invariants. | `StraightSlot2DIR(ProfileIR)`, `CurvedSlot2DIR(ProfileIR)` | `_ccw_sweep` |
| `primitives2d/text.py` | 52 | Native-independent editable sketch text intent. | `Text2DIR(ProfileIR)` | — |
| `primitives3d/__init__.py` | 17 | Typed three-dimensional primitive intent. | — | — |
| `primitives3d/box.py` | 54 | Backend-independent model intent. | `BoxIR(PrimitiveGeometryIR)` | — |
| `primitives3d/cone.py` | 125 | Neutral cone and frustum intent and exact oriented support intervals. | `ConeIR(PrimitiveGeometryIR)` | `_extreme` |
| `primitives3d/cylinder.py` | 78 | Backend-neutral centered cylinder intent. | `CylinderIR(PrimitiveGeometryIR)` | — |
| `primitives3d/hole.py` | 309 | Target-dependent drilling intent and typed hole options. | `Depth(Enum)`, `CounterboreIR`, `CountersinkIR`, `HoleThreadIR`, `HoleIR(SourceOperationIR)` | `validate_tip_angle`, `_validate_recess` |
| `primitives3d/plastic.py` | 216 | Typed native plastic feature intent applied to one receiving body. | `BossIR`, `LipIR`, `RestIR`, `SnapFitIR`, `PlasticIR(SourceOperationIR)` | `plastic_arguments`, `_validate`, `_invalid` |
| `primitives3d/primitive.py` | 41 | Neutral analytical properties of authored solid primitives. | `PrimitiveGeometryIR(OperationIR, ABC)` | — |
| `primitives3d/sphere.py` | 36 | Backend-neutral centered sphere intent. | `SphereIR(PrimitiveGeometryIR)` | — |
| `primitives3d/torus.py` | 40 | Backend-neutral ring torus intent. | `TorusIR(PrimitiveGeometryIR)` | — |
| `profile_selection.py` | 88 | Native-independent exact region and initial grid selection intent. | `PointProfileSelectionIR`, `PatternProfileSelectionIR` | `_invalid` |
| `revolve.py` | 103 | Neutral native revolution intent and an owner-local axis line. | `AxisLineIR`, `RevolveIR(OperationIR)` | `_invalid` |
| `scalar.py` | 249 | Backend-neutral scalar expressions and numeric inspection. | `ScalarIR(ABC)`, `LiteralIR(ScalarIR)`, `NegateIR(ScalarIR)`, `BinaryIR(ScalarIR)`, `FunctionIR(ScalarIR)` | `scalar_value`, `add_scalar`, `scale_scalar`, `scale_length_by`, `maximum_scalar` |
| `shape.py` | 2351 | Immutable common geometry and placement contract. | `ShapeIR`, `BooleanIR(AuthoredOriginIR)`, `JointCutIR(OperationIR)`, `SplitIR(OperationIR)`, `SplitSideIR`, `ScaleIR(AuthoredOriginIR)`, `BodyMoveIR(SourceOperationIR)`, `FeatureMirrorIR(SourceOperationIR)`, `BodyMirrorIR(SourceOperationIR)`, `BodyCopyIR(SourceOperationIR)`, `BodyRenameIR(SourceOperationIR)`, `BodyRotateIR(SourceOperationIR)`, `BodyPatternIR(SourceOperationIR)`, `Face`, `Reference`, `AttachmentIR(OperationIR)`, `AlignmentIR(OperationIR)`, `EdgeModifierIR(SourceOperationIR)`, `ShellIR(SourceOperationIR)`, `DraftIR(SourceOperationIR)` | `body_label`, `split_history`, `has_scale_history`, `_anchor`, `_anchor_offset`, `_primitive_cardinal_datum`, `_requires_ordered_literal_move`, `_move_partition`, `_rigid_datum_operation`, `_has_extrusion_datum`, `_extrusion_datum`, `_joint_result_reference`, `_split_result_reference`, `_scale_pivot_relative`, `_invalid_scale`, `_scale_result_reference` |
| `sheet_metal.py` | 648 | Native-independent sheet rules, creation and continuation history. | `SheetRuleIR`, `SheetBaseIR(OperationIR)`, `SheetContourFlangeIR(OperationIR)`, `SheetFoldIR(SourceOperationIR)`, `SheetEdgeFlangeIR(SourceOperationIR)`, `SheetHemIR(SourceOperationIR)`, `SheetPathFlangeIR(SourceOperationIR)`, `SheetPerforateIR(SourceOperationIR)` | `valid_sheet_history`, `is_direct_sheet_cut`, `is_optional_sheet_cut`, `_flat_sheet_base`, `_full_depth_cut`, `_is_flat_sheet_cut`, `_require_sheet`, `_sheet_edges`, `_fixed_point`, `_angle`, `_invalid` |
| `sketch.py` | 332 | Immutable sketch ownership and compatibility exports for profile intent. | `SketchIR` | — |
| `sketch_dimensions.py` | 413 | Driving dimensions on explicitly declared solver seed geometry. | `SketchLengthDimensionIR`, `SketchAngleDimensionIR`, `SketchCoordinateDimensionIR`, `SketchGeometricConstraintIR`, `SketchDimensionsIR` | `_connected_curves`, `_curve`, `_number`, `_seed`, `_invalid` |
| `sketch_pattern.py` | 291 | Neutral sketch copy operations, with owner-local source references. | `PatternSourceIR`, `RectangularPatternIR`, `CircularPatternIR`, `SketchMirrorIR` | `_finite`, `_direction`, `_alignment`, `_invalid` |
| `sketch_reference.py` | 247 | Owner-local references for authored sketch relationships. | `SketchReferenceIR`, `SketchProjectionIR`, `ProjectedCurveReferenceIR` | `sketch_reference`, `resolve_sketch_reference`, `endpoint_reference`, `_invalid` |

## Direct CBPF import edges

- `__init__.py`: `cbpf.ir.component`, `cbpf.ir.extrude`, `cbpf.ir.loft`, `cbpf.ir.model`, `cbpf.ir.primitives3d`, `cbpf.ir.revolve`, `cbpf.ir.shape`, `cbpf.ir.sketch`.
- `assembly_placement.py`: `cbpf.ir.component`, `cbpf.ir.coordinates`, `cbpf.ir.parameter`, `cbpf.ir.pose`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.rotation`.
- `automatic_patterns.py`: `cbpf.ir.component`, `cbpf.ir.configuration`, `cbpf.ir.extrude`, `cbpf.ir.operations.history`, `cbpf.ir.parameter`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sheet_metal`, `cbpf.ir.sketch`, `cbpf.ir.sketch_pattern`.
- `component.py`: `cbpf.ir.assembly_placement`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.pattern_quantities`, `cbpf.ir.presentation`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.anchor`, `cbpf.shared.geometry.anchor_frame`, `cbpf.shared.geometry.keep`, `cbpf.shared.geometry.vector`.
- `configuration.py`: `cbpf.ir.component`, `cbpf.ir.operations.history`, `cbpf.ir.parameter`, `cbpf.ir.primitives3d.box`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sheet_metal`, `cbpf.shared.diagnostics`.
- `construction_plane.py`: `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.parameter`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.rotation`.
- `coordinates.py`: `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.rotation`.
- `dimensions.py`: `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `drawing.py`: `cbpf.ir.component`, `cbpf.shared.diagnostics`.
- `exploded_view.py`: `cbpf.ir.component`, `cbpf.shared.diagnostics`.
- `extrude.py`: `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.profile_selection`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.direction`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`.
- `loft.py`: `cbpf.ir.coordinates`, `cbpf.ir.operations.history`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`.
- `model.py`: `cbpf.ir.automatic_patterns`, `cbpf.ir.component`, `cbpf.ir.configuration`, `cbpf.ir.drawing`, `cbpf.ir.exploded_view`, `cbpf.ir.parameter`, `cbpf.ir.parameter_edits`, `cbpf.ir.parameter_units`, `cbpf.ir.shape`.
- `operations/__init__.py`: —.
- `operations/history.py`: `cbpf.ir.primitives3d.hole`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`.
- `operations/origin.py`: `cbpf.ir.operations.history`, `cbpf.ir.shape`.
- `operations/profile.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `parameter.py`: `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `parameter_edits.py`: `cbpf.ir.parameter`, `cbpf.ir.parameter_units`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `parameter_units.py`: `cbpf.ir.parameter`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `pattern_quantities.py`: `cbpf.ir.dimensions`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `pose.py`: `cbpf.ir.component`, `cbpf.ir.coordinates`, `cbpf.ir.scalar`, `cbpf.shared.geometry.rotation`.
- `presentation.py`: `cbpf.shared.diagnostics`.
- `primitives2d/__init__.py`: —.
- `primitives2d/circle.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/contour.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/ellipse.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/open_chain.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/profile.py`: `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `primitives2d/rectangle.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/regular_polygon.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/rounded_rectangle.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/slot.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `primitives2d/text.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `primitives3d/__init__.py`: `cbpf.ir.primitives3d.box`, `cbpf.ir.primitives3d.cone`, `cbpf.ir.primitives3d.cylinder`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.primitives3d.sphere`, `cbpf.ir.primitives3d.torus`.
- `primitives3d/box.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.scalar`.
- `primitives3d/cone.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`.
- `primitives3d/cylinder.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`.
- `primitives3d/hole.py`: `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.operations.origin`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`.
- `primitives3d/plastic.py`: `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.operations.origin`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.faces`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.vector`.
- `primitives3d/primitive.py`: `cbpf.ir.operations.history`, `cbpf.ir.scalar`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`.
- `primitives3d/sphere.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.scalar`.
- `primitives3d/torus.py`: `cbpf.ir.dimensions`, `cbpf.ir.primitives3d.primitive`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `profile_selection.py`: `cbpf.ir.pattern_quantities`, `cbpf.ir.sketch`, `cbpf.ir.sketch_pattern`, `cbpf.shared.diagnostics`.
- `revolve.py`: `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.vector`.
- `scalar.py`: `cbpf.shared.diagnostics`.
- `shape.py`: `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.extrude`, `cbpf.ir.loft`, `cbpf.ir.operations.history`, `cbpf.ir.operations.origin`, `cbpf.ir.pattern_quantities`, `cbpf.ir.presentation`, `cbpf.ir.primitives3d`, `cbpf.ir.primitives3d.hole`, `cbpf.ir.primitives3d.plastic`, `cbpf.ir.revolve`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.faces`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.rotation`, `cbpf.shared.geometry.scale_pivot`.
- `sheet_metal.py`: `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.extrude`, `cbpf.ir.operations.history`, `cbpf.ir.operations.origin`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives3d.cylinder`, `cbpf.ir.primitives3d.hole`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sketch`, `cbpf.ir.sketch_pattern`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.faces`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`.
- `sketch.py`: `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.profile`, `cbpf.ir.primitives2d.circle`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.ellipse`, `cbpf.ir.primitives2d.open_chain`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.primitives2d.rectangle`, `cbpf.ir.primitives2d.regular_polygon`, `cbpf.ir.primitives2d.rounded_rectangle`, `cbpf.ir.primitives2d.slot`, `cbpf.ir.primitives2d.text`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sketch_dimensions`, `cbpf.ir.sketch_pattern`, `cbpf.ir.sketch_reference`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.rotation`.
- `sketch_dimensions.py`: `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.primitives2d.circle`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.open_chain`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.ir.sketch_reference`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.plane`.
- `sketch_pattern.py`: `cbpf.ir.dimensions`, `cbpf.ir.pattern_quantities`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `sketch_reference.py`: `cbpf.ir.extrude`, `cbpf.ir.primitives2d.circle`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.ellipse`, `cbpf.ir.primitives2d.open_chain`, `cbpf.ir.shape`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.plane`.
