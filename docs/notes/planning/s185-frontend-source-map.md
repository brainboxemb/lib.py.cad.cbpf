# S185 — Frontend source map

Exact source revision: `36bea7f42c9538560623d5ae6084c74eaa23d3c9`. Annex of the [R6 source ownership inventory](s185-source-ownership-inventory.md).

All 54 Python modules under frontend were fetched at this exact revision, covering 7,363 source lines, 63 lexical top-level class declarations and 129 lexical top-level function declarations. The table maps the declarations and module's own stated purpose; it is not a claim that every method has passed the responsibility audit. The initial 248-file product tree was expanded to 250 by the operation package relocation. Counts include package initializers and private declarations; imports, nested classes and assigned aliases are not class declarations.

## Reviewed architecture paths

| Responsibility | Actual source owner | Review result |
| --- | --- | --- |
| Root ownership and atomic application | authoring.py; bodies/shape.py; features/feature.py; operations/application.py; operations/creation.py | Creation and applied operations now share the material commit. The generic commit still resides in the large Shape facade; review relocation separately without adding a parallel transaction. |
| Extrude, Loft, Revolve, sheet creation | operations/extrusion.py; operations/loft.py; sketch.py; primitives2d/shape.py | Shared creation and one extrusion constructor in candidate. Operation-specific input constraints remain. Revolve axis conversion and sheet construction are still in Sketch; review common reference and operation owners. |
| Analytic solids and composed constructors | primitives3d/*; bodies/shape.py | Box/Cone/Cylinder/Sphere/Torus inherit Shape; Tube/TaperedBox are functions composing other features. Hole and plastic features are placed operands, not independent Shape instances. Retain the distinction; review shared placement/application and constructor policy. |
| Sketch and independent planar expressions | sketch.py; primitives2d/shape.py; primitives2d/contour.py; primitives2d/path*.py | Entity handles and independent planar material values share Shape2D; lifecycle differs inside and outside a Sketch. Sketch operation type union and concrete suppression validation remain open in IR. |
| Definitions and occurrences | components/component.py; components/parameters.py; components/properties.py | Component and Occurrence already share _Placement. ComponentFactory and instance-key logic belong to reusable definition creation, not geometry. IR chronology and serialization review is open. |
| References and frames | axis_line.py; construction_plane.py; named_references.py; provenance.py | The axis value currently imports AxisLineIR from revolve rather than a neutral reference owner. These root modules need responsibility-oriented reference grouping; do not rename until every caller and dependency is checked. |
| Parameters, quantities and presentation | parameters/*; pattern_inputs.py; configuration.py; presentation.py; coordinates.py | Existing scalar expressions and compensation are shared. Review frontend quantity conversion and configuration/presentation ownership; avoid moving pure conversions into unrelated geometry objects. |

## Module and declared class map

| Module | Lines | Declared responsibility (module description) | Top-level classes | Top-level functions |
| --- | ---: | --- | --- | --- |
| `__init__.py` | 96 | Public frontend modeling objects. | — | — |
| `authoring.py` | 278 | Context-local root collection and component ownership. | `AuthoringScope` | `collect_roots`, `collect_component`, `find_definition`, `remember_definition`, `require_owned`, `require_body_copy_source`, `require_copy_source`, `active_owner_roots`, `require_material_roots`, `require_root_occurrence_pattern`, `register_placement`, `require_final_configuration`, `require_final_parameter_edit`, `require_final_drawing`, `require_final_exploded`, `require_application`, `track_owned`, `atomic_registration`, `register` |
| `axis_line.py` | 49 | Public owner-local axis value for exact native revolutions. | `AxisLine` | — |
| `bodies/__init__.py` | 1 | Common authored body operations and composition. | — | — |
| `bodies/shape.py` | 1586 | User-facing geometry operations over one immutable intent. | `Shape` | `cut`, `_require_exclusive_roots`, `_commit_exclusive`, `_commit_application` |
| `components/__init__.py` | 1 | Component definitions, occurrences and scoped parameters. | — | — |
| `components/component.py` | 1209 | Author a named component in its own local geometry scope. | `_Placement(ABC)`, `Component(_Placement)`, `OccurrencePattern`, `Occurrence(_Placement)`, `Assembly(Component)`, `ChildReference`, `ComponentFactory(Protocol[_FactoryT])` | `component`, `component`, `component`, `assembly`, `assembly`, `assembly`, `ordered_occurrence_roots`, `_component_factory`, `_definition_variant`, `_attach`, `_datum`, `_relative_place`, `_compose_assembly`, `_assembly_members`, `_copy_occurrence`, `_place`, `_require_before_pattern` |
| `components/parameters.py` | 185 | Bind component instances without changing class or occurrence identity. | `_Identity` | `mark_component_factory`, `is_component_factory`, `select_component_root`, `take_root_binding`, `instantiate_component`, `instance_arguments`, `_argument_key`, `_uses_fields`, `_field_arguments`, `_constructor_arguments`, `_class_fields` |
| `components/properties.py` | 56 | Immutable authoring properties for reusable component definitions. | `ComponentProperties` | — |
| `configuration.py` | 88 | Normalize final-model configuration authoring to typed neutral intent. | — | `configuration`, `suppression_configuration` |
| `construction_plane.py` | 31 | Normalize authored construction-plane scalars at the frontend boundary. | — | `plane_intent`, `_scalar`, `_xyz` |
| `coordinates.py` | 27 | Normalize authored planar coordinates while preserving scalar identity. | — | `point2d` |
| `features/__init__.py` | 1 | Authored named feature ownership. | — | — |
| `features/feature.py` | 117 | Explicit named history references for supported authored operations. | `Feature` | `feature`, `feature_reference`, `capture_feature`, `prepare_capture`, `_invalid` |
| `named_references.py` | 65 | Read-only collections of authored contour references. | `NamedReferences(Mapping[str, T])` | `vertices`, `segments` |
| `operations/__init__.py` | 5 | Frontend operation application contracts. | — | — |
| `operations/application.py` | 28 | Internal contract for applying authored operands to a material receiver. | `Operand(Protocol)`, `Application` | — |
| `operations/creation.py` | 12 | Create and register a solid from its original authored operation. | — | `create_solid` |
| `operations/extrusion.py` | 95 | Author one solid extrusion from a completed planar source. | `ToObject` | `reference_plane`, `extrusion_distance`, `create_extrusion`, `_side` |
| `operations/loft.py` | 35 | Author a solid loft from two completed sketch sections. | — | `Loft` |
| `parameters/__init__.py` | 33 | Frontend scalar authoring and parameter expression interface. | — | — |
| `parameters/cadmath.py` | 41 | Symbolic CAD mathematics over ordinary numbers or editable parameters. | — | `min`, `max`, `sqrt`, `abs`, `round`, `floor`, `atan` |
| `parameters/compensation.py` | 124 | Explicit scalar compensation for manufactured mating dimensions. | `Compensation` | `grow`, `shrink`, `_adjust`, `_validate_scalar`, `_validate_literal` |
| `parameters/edits.py` | 17 | Convert authored set calls to neutral, ordered parameter edit batches. | — | `parameter_edit` |
| `parameters/expressions.py` | 276 | Public symbolic scalar values and arithmetic helpers. | `Expression`, `Parameter(Expression)` | `track_parameter_declarations`, `track_num_reads`, `num`, `half`, `midpoint`, `dimension_value`, `round_dimension`, `bind_parameter`, `bind_root_value`, `scalar_function`, `_parameter_names`, `_scalar_ir` |
| `pattern_inputs.py` | 68 | Shared conversion of public rectangular pattern direction arguments. | — | `rectangular_inputs`, `_dimensions` |
| `presentation.py` | 19 | Public construction of immutable, geometry-independent material values. | — | `Material` |
| `primitives2d/__init__.py` | 57 | Frontend planar primitives and their common contract. | — | — |
| `primitives2d/circle.py` | 18 | Public circle primitive. | `Circle2D(Shape2D)` | — |
| `primitives2d/contour.py` | 143 | Common authored contour name inspection and allocation. | `Contour2D(Shape2D)` | `allocate_names`, `_reflect`, `_invalid` |
| `primitives2d/ellipse.py` | 13 | Public ellipse primitive. | `Ellipse2D(Shape2D)` | — |
| `primitives2d/path.py` | 101 | Normalize declarative path elements to the shared contour IR. | `Path2D(Contour2D)` | `_normalize` |
| `primitives2d/path_elements.py` | 242 | Typed declarative path authoring elements. | `NormalizedSegment`, `Start`, `LineTo`, `LineBy`, `Right(LineBy)`, `Left(LineBy)`, `Up(LineBy)`, `Down(LineBy)`, `ArcTo`, `ArcBy`, `Close` | `_add` |
| `primitives2d/polygon.py` | 74 | Point-based closed contour authoring. | `Polygon2D(Contour2D)` | `_point`, `_invalid` |
| `primitives2d/rectangle.py` | 18 | Public rectangle primitive. | `Rectangle2D(Shape2D)` | — |
| `primitives2d/regular_polygon.py` | 25 | Public regular polygon primitive. | `RegularPolygon2D(Shape2D)` | — |
| `primitives2d/rounded_rectangle.py` | 17 | Public rounded rectangle primitive. | `RoundedRectangle2D(Shape2D)` | — |
| `primitives2d/shape.py` | 116 | Common planar shape operations and sketch-owned entity handles. | `Shape2D` | — |
| `primitives2d/slot.py` | 105 | Public production-compatible straight slot constructors. | `SlotCenterToCenter2D(Shape2D)`, `SlotOverall2D(Shape2D)`, `SlotCenterPoint2D(Shape2D)`, `SlotArcThreePoint2D(Shape2D)`, `SlotArcCenter2D(Shape2D)` | — |
| `primitives2d/text.py` | 23 | Editable sketch lettering. | `Text2D(Shape2D)` | — |
| `primitives3d/__init__.py` | 35 | Frontend geometry objects and their common contract. | — | — |
| `primitives3d/box.py` | 46 | Public CAD primitives. | `Box(Shape)` | — |
| `primitives3d/cone.py` | 47 | Public cone and frustum primitive. | `Cone(Shape)` | — |
| `primitives3d/cylinder.py` | 38 | Public cylinder primitive. | `Cylinder(Shape)` | — |
| `primitives3d/hole.py` | 500 | Target-dependent native drilling intent, independent of any backend. | `Hole`, `CounterboreHole(Hole)`, `CountersinkHole(Hole)`, `ThreadedHole(Hole)`, `PlacedHole` | `_compose`, `_add`, `_relative`, `_transform`, `_invalid`, `_initialize` |
| `primitives3d/plastic.py` | 164 | Production-compatible target-dependent plastic features. | `PlasticFeature`, `PlacedPlasticFeature` | `Boss`, `Lip`, `Rest`, `SnapFit` |
| `primitives3d/sphere.py` | 34 | Public sphere primitive. | `Sphere(Shape)` | — |
| `primitives3d/tapered_box.py` | 75 | A straight rectangular base with an inward drafted upper section. | — | `TaperedBox`, `_positive` |
| `primitives3d/torus.py` | 34 | Public ring torus primitive. | `Torus(Shape)` | — |
| `primitives3d/tube.py` | 132 | Production-compatible hollow sections composed from existing solid features. | — | `Tube`, `RectTube`, `OvalTube`, `_positive`, `_invalid` |
| `provenance.py` | 23 | Read authored contour definitions through the shared operation history. | — | `contours` |
| `sketch.py` | 678 | Scoped authoring of one native-independent sketch. | `Sketch`, `SketchChain`, `OpenSketchChain`, `SketchPattern`, `SketchProfileSelection` | `active_sketch`, `_pattern_direction`, `_scope_error` |
| `transformations/__init__.py` | 1 | Shared frontend transformation intent. | — | — |
| `transformations/rotation.py` | 61 | Normalize public rotation call forms without choosing execution semantics. | — | `rotation_arguments`, `rotation_arguments`, `rotation_arguments` |

## Direct CBPF import edges

These are lexical `from cbpf... import` edges extracted from the fetched source, including conditional imports. They are evidence for reviewing module ownership, not a proof of runtime dependency cycles or a replacement for the existing AST import-policy tests.

- `__init__.py`: `cbpf.frontend.components.component`, `cbpf.frontend.primitives2d`, `cbpf.frontend.primitives3d`, `cbpf.frontend.sketch`.
- `authoring.py`: `cbpf.shared.diagnostics`.
- `axis_line.py`: `cbpf.frontend.parameters`, `cbpf.ir.coordinates`, `cbpf.ir.revolve`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`.
- `bodies/__init__.py`: —.
- `bodies/shape.py`: `cbpf.frontend.authoring`, `cbpf.frontend.configuration`, `cbpf.frontend.construction_plane`, `cbpf.frontend.features.feature`, `cbpf.frontend.named_references`, `cbpf.frontend.operations`, `cbpf.frontend.parameters`, `cbpf.frontend.parameters.edits`, `cbpf.frontend.pattern_inputs`, `cbpf.frontend.primitives3d.hole`, `cbpf.frontend.primitives3d.plastic`, `cbpf.frontend.provenance`, `cbpf.frontend.sketch`, `cbpf.frontend.transformations.rotation`, `cbpf.ir.component`, `cbpf.ir.configuration`, `cbpf.ir.operations.history`, `cbpf.ir.parameter_edits`, `cbpf.ir.presentation`, `cbpf.ir.shape`, `cbpf.ir.sheet_metal`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.scale_pivot`.
- `components/__init__.py`: —.
- `components/component.py`: `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.components.parameters`, `cbpf.frontend.components.properties`, `cbpf.frontend.configuration`, `cbpf.frontend.features.feature`, `cbpf.frontend.parameters`, `cbpf.frontend.parameters.compensation`, `cbpf.frontend.parameters.edits`, `cbpf.frontend.sketch`, `cbpf.frontend.transformations.rotation`, `cbpf.ir.assembly_placement`, `cbpf.ir.component`, `cbpf.ir.configuration`, `cbpf.ir.drawing`, `cbpf.ir.exploded_view`, `cbpf.ir.parameter_edits`, `cbpf.ir.presentation`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.anchor_frame`, `cbpf.shared.geometry.vector`.
- `components/parameters.py`: `cbpf.frontend.parameters`, `cbpf.shared.diagnostics`.
- `components/properties.py`: `cbpf.frontend.parameters.compensation`, `cbpf.ir.presentation`, `cbpf.shared.diagnostics`.
- `configuration.py`: `cbpf.frontend.features.feature`, `cbpf.frontend.parameters`, `cbpf.ir.configuration`, `cbpf.ir.parameter`, `cbpf.ir.parameter_units`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`.
- `construction_plane.py`: `cbpf.frontend.parameters`, `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.plane`.
- `coordinates.py`: `cbpf.frontend.parameters`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`.
- `features/__init__.py`: —.
- `features/feature.py`: `cbpf.ir.configuration`, `cbpf.ir.operations.history`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`.
- `named_references.py`: `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.contour_reference`.
- `operations/__init__.py`: `cbpf.frontend.operations.application`.
- `operations/application.py`: `cbpf.ir.operations.history`, `cbpf.ir.shape`.
- `operations/creation.py`: `cbpf.frontend.bodies.shape`, `cbpf.ir.operations.history`, `cbpf.ir.shape`.
- `operations/extrusion.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.construction_plane`, `cbpf.frontend.operations.creation`, `cbpf.frontend.parameters`, `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.extrude`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.profile_selection`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.direction`, `cbpf.shared.geometry.plane`.
- `operations/loft.py`: `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.operations.creation`, `cbpf.frontend.sketch`, `cbpf.ir.loft`, `cbpf.shared.diagnostics`.
- `parameters/__init__.py`: `cbpf.frontend.parameters.expressions`.
- `parameters/cadmath.py`: `cbpf.frontend.parameters.expressions`.
- `parameters/compensation.py`: `cbpf.frontend.parameters.expressions`, `cbpf.shared.diagnostics`.
- `parameters/edits.py`: `cbpf.frontend.authoring`, `cbpf.frontend.parameters.expressions`, `cbpf.ir.parameter_edits`, `cbpf.ir.scalar`.
- `parameters/expressions.py`: `cbpf.ir.parameter`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `pattern_inputs.py`: `cbpf.frontend.parameters`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`.
- `presentation.py`: `cbpf.ir.presentation`.
- `primitives2d/__init__.py`: `cbpf.frontend.primitives2d.circle`, `cbpf.frontend.primitives2d.ellipse`, `cbpf.frontend.primitives2d.path`, `cbpf.frontend.primitives2d.path_elements`, `cbpf.frontend.primitives2d.polygon`, `cbpf.frontend.primitives2d.rectangle`, `cbpf.frontend.primitives2d.regular_polygon`, `cbpf.frontend.primitives2d.rounded_rectangle`, `cbpf.frontend.primitives2d.shape`, `cbpf.frontend.primitives2d.slot`, `cbpf.frontend.primitives2d.text`.
- `primitives2d/circle.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/contour.py`: `cbpf.frontend.authoring`, `cbpf.frontend.named_references`, `cbpf.frontend.primitives2d.shape`, `cbpf.frontend.sketch`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.axis`.
- `primitives2d/ellipse.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/path.py`: `cbpf.frontend.coordinates`, `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.contour`, `cbpf.frontend.primitives2d.path_elements`, `cbpf.ir.parameter`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.scalar`, `cbpf.ir.sketch`.
- `primitives2d/path_elements.py`: `cbpf.frontend.coordinates`, `cbpf.frontend.parameters`, `cbpf.ir.dimensions`, `cbpf.ir.scalar`.
- `primitives2d/polygon.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.contour`, `cbpf.ir.scalar`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`.
- `primitives2d/rectangle.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/regular_polygon.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/rounded_rectangle.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/shape.py`: `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.operations.extrusion`, `cbpf.frontend.parameters`, `cbpf.frontend.sketch`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.direction`.
- `primitives2d/slot.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.sketch`.
- `primitives2d/text.py`: `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.frontend.sketch`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`.
- `primitives3d/__init__.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.primitives3d.box`, `cbpf.frontend.primitives3d.cone`, `cbpf.frontend.primitives3d.cylinder`, `cbpf.frontend.primitives3d.hole`, `cbpf.frontend.primitives3d.sphere`, `cbpf.frontend.primitives3d.tapered_box`, `cbpf.frontend.primitives3d.torus`, `cbpf.frontend.primitives3d.tube`.
- `primitives3d/box.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.ir`, `cbpf.shared.geometry`.
- `primitives3d/cone.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.ir`, `cbpf.shared.geometry`.
- `primitives3d/cylinder.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.ir`, `cbpf.shared.geometry`.
- `primitives3d/hole.py`: `cbpf.frontend.authoring`, `cbpf.frontend.operations`, `cbpf.frontend.parameters`, `cbpf.frontend.transformations.rotation`, `cbpf.ir.coordinates`, `cbpf.ir.dimensions`, `cbpf.ir.operations.history`, `cbpf.ir.primitives3d.hole`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.frame`, `cbpf.shared.geometry.rotation`.
- `primitives3d/plastic.py`: `cbpf.frontend.authoring`, `cbpf.frontend.operations`, `cbpf.frontend.parameters`, `cbpf.ir.coordinates`, `cbpf.ir.operations.history`, `cbpf.ir.primitives3d.plastic`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`.
- `primitives3d/sphere.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.ir`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`.
- `primitives3d/tapered_box.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.frontend.parameters.cadmath`, `cbpf.frontend.primitives2d.rectangle`, `cbpf.frontend.sketch`, `cbpf.ir.dimensions`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`.
- `primitives3d/torus.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.ir`, `cbpf.shared.geometry`.
- `primitives3d/tube.py`: `cbpf.frontend.bodies.shape`, `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.ellipse`, `cbpf.frontend.primitives3d.box`, `cbpf.frontend.primitives3d.cylinder`, `cbpf.frontend.sketch`, `cbpf.ir.dimensions`, `cbpf.ir.scalar`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`.
- `provenance.py`: `cbpf.ir.shape`, `cbpf.ir.sketch`.
- `sketch.py`: `cbpf.frontend.authoring`, `cbpf.frontend.axis_line`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.construction_plane`, `cbpf.frontend.coordinates`, `cbpf.frontend.operations.creation`, `cbpf.frontend.operations.extrusion`, `cbpf.frontend.parameters`, `cbpf.frontend.pattern_inputs`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.construction_plane`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.open_chain`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.profile_selection`, `cbpf.ir.revolve`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sheet_metal`, `cbpf.ir.sketch`, `cbpf.ir.sketch_pattern`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.axis`, `cbpf.shared.geometry.direction`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.vector`.
- `transformations/__init__.py`: —.
- `transformations/rotation.py`: `cbpf.frontend.parameters`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`.
