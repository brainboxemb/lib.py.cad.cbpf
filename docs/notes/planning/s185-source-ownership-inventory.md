# S185 — Source ownership inventory

Accepted S185: DEV `65c25d96`, permanent 50474387794, exact archive `3177c3db`. The [completion review](../../dhf/history/reviews/step0185-semantic-revolved-edges.md) closes the bounded R6 findings. The inventory below retains its original source baseline and chronological evidence; inventory-only rows are not retroactively called method reviews.

Exact inspected source: `b6a9b811e4464b18ee81b1c7fb37347bd023be1a`. Working annex of Change 0454 and existing R6 audit finding. Scope: the entire product package, 248 Python modules. Every path is inventoried against the immutable Git tree. Only rows marked inspected have been read for their declared classes, entry points and imports in this inventory pass. A listed path is not a reviewed or closed architecture finding.

## First inspected modules

| Source module | Lines | Declared top-level classes | Declared top-level functions |
| --- | ---: | --- | --- |
| `frontend/sketch.py` | 693 | `Sketch`, `SketchChain`, `OpenSketchChain`, `SketchPattern`, `SketchProfileSelection` | `active_sketch`, `_pattern_direction`, `_scope_error` |
| `frontend/primitives2d/shape.py` | 125 | `Shape2D` | — |
| `frontend/extrusion.py` | 60 | `ToObject` | `reference_plane`, `extrusion_distance`, `_side` |
| `frontend/loft.py` | 35 | — | `Loft` |
| `frontend/operations.py` | 28 | `Operand(Protocol)`, `Application` | — |

Class/function extraction is a lexical top-level inventory, not semantic analysis. Imported aliases and nested classes are not declared classes. Method-level review is still required. The exact module list below is the coverage denominator, not a progress claim.

## Responsibility gaps

| ID | Actual owners and defect | Correction / exit evidence |
| --- | --- | --- |
| R6.a | frontend/sketch.py and frontend/primitives2d/shape.py both construct ExtrudeIR, wrap ShapeIR and register the result; frontend/extrusion.py handles only input conversion; frontend/loft.py is a root-level creation function. | One solid creation path and common extrusion construction, operation modules in an operation package; preserve each public facade, ownership, argument restrictions and symbolic values. |
| R6.b | frontend/extrusion.py reference_plane converts construction plane references while plane_intent is already a shared converter. | Keep extrusion-specific diagnostics and reference constraints; use the existing plane conversion rather than introduce a second reference object or new public API. |
| R6.c | ir/shape.py PrimitiveIR enumerates five concrete classes despite PrimitiveGeometryIR (previous source review). | Review every consumer and use common capability where appropriate; retain concrete engine support checks and geometry-specific calculations. |
| R6.d | ir/sketch.py validates a concrete operation union and inspects RectangularPatternIR suppression at the owner (previous source review). | Explicit sketch-operation behavior and local source resolution; preserve sketch-local indices and independent profile semantics. |
| R6.e | ir/component.py validate_owner and owner_dict enumerate operation families (previous source review). | Review owner chronology, roles, placement and serialization; preserve separate definition/occurrence identities and paired partition accounting. |
| R6.f | Remaining source modules not semantically reviewed in this inventory pass. | Inspect all modules from inventory, record actual responsibilities and source anchors; no broad closure or speculative framework. |

## Source inventory (exact tree)

| Module | Review state | Blob |
| --- | --- | --- |
| `__init__.py` | Tree inventory only | `65d6e3e95587` |
| `__main__.py` | Tree inventory only | `3dcc19e8afdb` |
| `backend/__init__.py` | Tree inventory only | `79c8220381fb` |
| `backend/core/__init__.py` | Tree inventory only | `98ffedaae887` |
| `backend/core/assembly.py` | Tree inventory only | `fa7ef675d771` |
| `backend/core/contracts.py` | Tree inventory only | `5cb6cf81bee3` |
| `backend/core/execution.py` | Tree inventory only | `8c249953b308` |
| `backend/core/mcp_session.py` | Tree inventory only | `007e92dd484f` |
| `backend/core/references.py` | Tree inventory only | `c3ec517cd9fe` |
| `backend/core/stub_connector.py` | Tree inventory only | `f18b422092b9` |
| `backend/core/transport.py` | Tree inventory only | `1bc3172741d6` |
| `backend/execution.py` | Tree inventory only | `9b9141f81f8e` |
| `backend/mcp_session.py` | Tree inventory only | `7ece82f708d7` |
| `backend/mitcad/__init__.py` | Tree inventory only | `7399826e4d6c` |
| `backend/mitcad/backend.py` | Tree inventory only | `162e9b9ff8e1` |
| `backend/mitcad/connector.py` | Tree inventory only | `3b1186a8c15e` |
| `backend/mitcad/plan.py` | Tree inventory only | `613803a6a67d` |
| `backend/mitcad/session.py` | Tree inventory only | `14be4598e646` |
| `backend/mitcad/topology.py` | Tree inventory only | `4f13249868ec` |
| `backend/references.py` | Tree inventory only | `e8caf29cae6f` |
| `backend/solidcraft/__init__.py` | Tree inventory only | `39fe2841d225` |
| `backend/solidcraft/assembly_ownership.py` | Tree inventory only | `01499dc45b88` |
| `backend/solidcraft/backend.py` | Tree inventory only | `60a61d0627bb` |
| `backend/solidcraft/commands/__init__.py` | Tree inventory only | `7e5c64a89ba4` |
| `backend/solidcraft/commands/align.py` | Tree inventory only | `abe5abd9e609` |
| `backend/solidcraft/commands/box.py` | Tree inventory only | `e88d9f7c2349` |
| `backend/solidcraft/commands/combine.py` | Tree inventory only | `9465557503f1` |
| `backend/solidcraft/commands/command.py` | Tree inventory only | `c0dec63b567a` |
| `backend/solidcraft/commands/component.py` | Tree inventory only | `45fbe6e240d9` |
| `backend/solidcraft/commands/cone.py` | Tree inventory only | `94034465999d` |
| `backend/solidcraft/commands/construction_plane.py` | Tree inventory only | `d766cd062fc5` |
| `backend/solidcraft/commands/cylinder.py` | Tree inventory only | `296d0bdb0710` |
| `backend/solidcraft/commands/draft.py` | Tree inventory only | `7e41313e9e8f` |
| `backend/solidcraft/commands/edge_modifier.py` | Tree inventory only | `3d696b7212a8` |
| `backend/solidcraft/commands/extrude.py` | Tree inventory only | `221eb8fc9dbb` |
| `backend/solidcraft/commands/hole.py` | Tree inventory only | `fa934f9a443b` |
| `backend/solidcraft/commands/joint.py` | Tree inventory only | `8df0f19aec9f` |
| `backend/solidcraft/commands/loft.py` | Tree inventory only | `91de9a05e92c` |
| `backend/solidcraft/commands/mirror.py` | Tree inventory only | `4ee16286774a` |
| `backend/solidcraft/commands/move.py` | Tree inventory only | `acb96e002170` |
| `backend/solidcraft/commands/naming.py` | Tree inventory only | `d7fe8d7a655a` |
| `backend/solidcraft/commands/parameters.py` | Tree inventory only | `9ecf3c213281` |
| `backend/solidcraft/commands/pattern.py` | Tree inventory only | `41b4ed0a947a` |
| `backend/solidcraft/commands/plastic.py` | Tree inventory only | `4d3d873afb25` |
| `backend/solidcraft/commands/revolve.py` | Tree inventory only | `611e3a967f1a` |
| `backend/solidcraft/commands/rotate.py` | Tree inventory only | `572f8b870bc3` |
| `backend/solidcraft/commands/scale.py` | Tree inventory only | `e867347e9454` |
| `backend/solidcraft/commands/sheet_metal.py` | Tree inventory only | `6fd063ca5cec` |
| `backend/solidcraft/commands/shell.py` | Tree inventory only | `2d2bd70aa588` |
| `backend/solidcraft/commands/sketch.py` | Tree inventory only | `b2410ceb182b` |
| `backend/solidcraft/commands/sketch_pattern.py` | Tree inventory only | `1034ea6cc460` |
| `backend/solidcraft/commands/sphere.py` | Tree inventory only | `14b34a6e461d` |
| `backend/solidcraft/commands/split.py` | Tree inventory only | `deec75e6045a` |
| `backend/solidcraft/commands/torus.py` | Tree inventory only | `fb2a92d9556f` |
| `backend/solidcraft/configuration.py` | Tree inventory only | `103a27b9fd03` |
| `backend/solidcraft/connector.py` | Tree inventory only | `d9816bcbfa1f` |
| `backend/solidcraft/drawing.py` | Tree inventory only | `2fd02a1dfe31` |
| `backend/solidcraft/edges.py` | Tree inventory only | `8210f538982b` |
| `backend/solidcraft/embedded_connector.py` | Tree inventory only | `9372872afb0c` |
| `backend/solidcraft/executors/__init__.py` | Tree inventory only | `f774a02cbdb5` |
| `backend/solidcraft/executors/assembly.py` | Tree inventory only | `56112bffd979` |
| `backend/solidcraft/executors/context.py` | Tree inventory only | `7179e955bc6c` |
| `backend/solidcraft/executors/parameters.py` | Tree inventory only | `c0c56de99263` |
| `backend/solidcraft/executors/sheet_metal.py` | Tree inventory only | `53348fa2b95f` |
| `backend/solidcraft/executors/sketch.py` | Tree inventory only | `d065538cf75a` |
| `backend/solidcraft/executors/solid.py` | Tree inventory only | `fba2e297a5d9` |
| `backend/solidcraft/executors/topology.py` | Tree inventory only | `78b6fedaa452` |
| `backend/solidcraft/faces.py` | Tree inventory only | `6bfe8ac67906` |
| `backend/solidcraft/hole_entry.py` | Tree inventory only | `27114c6c5792` |
| `backend/solidcraft/joints.py` | Tree inventory only | `cb04f3719113` |
| `backend/solidcraft/named_edges.py` | Tree inventory only | `cc54bb847155` |
| `backend/solidcraft/pattern_alignment.py` | Tree inventory only | `16fb17a97206` |
| `backend/solidcraft/pattern_sources.py` | Tree inventory only | `79d6aa27130f` |
| `backend/solidcraft/presentation.py` | Tree inventory only | `25ce9f7c2794` |
| `backend/solidcraft/results.py` | Tree inventory only | `d7e2c22f8a98` |
| `backend/solidcraft/session.py` | Tree inventory only | `4c4cac6e8817` |
| `backend/solidcraft/shell_faces.py` | Tree inventory only | `d6a4fa007143` |
| `backend/solidcraft/sketch_dimensions.py` | Tree inventory only | `39e08b0d0440` |
| `backend/solidcraft/sketch_grid.py` | Tree inventory only | `57c08025153a` |
| `backend/solidcraft/sketch_projection.py` | Tree inventory only | `7423d2571932` |
| `backend/solidcraft/stub_connector.py` | Tree inventory only | `47286b8a872c` |
| `backend/solidcraft/text.py` | Tree inventory only | `0e8cfd74f3fc` |
| `backend/solidcraft/translators/__init__.py` | Tree inventory only | `a79e43d6cf97` |
| `backend/solidcraft/translators/booleans.py` | Tree inventory only | `40e6a01a99f5` |
| `backend/solidcraft/translators/construction_plane.py` | Tree inventory only | `06b482613ad5` |
| `backend/solidcraft/translators/datum.py` | Tree inventory only | `a036e1305a24` |
| `backend/solidcraft/translators/extrude.py` | Tree inventory only | `e76148e48377` |
| `backend/solidcraft/translators/loft.py` | Tree inventory only | `8d9c173bbb7c` |
| `backend/solidcraft/translators/modifiers.py` | Tree inventory only | `a28e5c03f452` |
| `backend/solidcraft/translators/parameters.py` | Tree inventory only | `4de3adfe209a` |
| `backend/solidcraft/translators/patterns.py` | Tree inventory only | `ebfc5561706b` |
| `backend/solidcraft/translators/plan.py` | Tree inventory only | `da9e2114555a` |
| `backend/solidcraft/translators/plastic.py` | Tree inventory only | `594802d5a3e2` |
| `backend/solidcraft/translators/primitives2d/__init__.py` | Tree inventory only | `c8d275b03eba` |
| `backend/solidcraft/translators/primitives2d/circle.py` | Tree inventory only | `265b6f5fcdcd` |
| `backend/solidcraft/translators/primitives2d/contour.py` | Tree inventory only | `1343696982d2` |
| `backend/solidcraft/translators/primitives2d/ellipse.py` | Tree inventory only | `94a357336d8f` |
| `backend/solidcraft/translators/primitives2d/primitive.py` | Tree inventory only | `3b0583bb03bd` |
| `backend/solidcraft/translators/primitives2d/rectangle.py` | Tree inventory only | `9928b7c4e39f` |
| `backend/solidcraft/translators/primitives2d/regular_polygon.py` | Tree inventory only | `9d9d827a5279` |
| `backend/solidcraft/translators/primitives2d/rounded_rectangle.py` | Tree inventory only | `8c45826447bb` |
| `backend/solidcraft/translators/primitives2d/slot.py` | Tree inventory only | `834aee376c79` |
| `backend/solidcraft/translators/primitives2d/text.py` | Tree inventory only | `06145091d5f7` |
| `backend/solidcraft/translators/primitives3d/__init__.py` | Tree inventory only | `dbaca48415b9` |
| `backend/solidcraft/translators/primitives3d/box.py` | Tree inventory only | `6d0dec1df4b4` |
| `backend/solidcraft/translators/primitives3d/cone.py` | Tree inventory only | `ce7418ed9032` |
| `backend/solidcraft/translators/primitives3d/cylinder.py` | Tree inventory only | `184626e9e0a8` |
| `backend/solidcraft/translators/primitives3d/primitive.py` | Tree inventory only | `e3a98e8c7700` |
| `backend/solidcraft/translators/primitives3d/sphere.py` | Tree inventory only | `9a12bef8ee1f` |
| `backend/solidcraft/translators/primitives3d/torus.py` | Tree inventory only | `528fd9f3cc94` |
| `backend/solidcraft/translators/revolve.py` | Tree inventory only | `ece8cdfca4df` |
| `backend/solidcraft/translators/shape.py` | Tree inventory only | `b3f93793a2a0` |
| `backend/solidcraft/translators/sheet_metal.py` | Tree inventory only | `747b50f6b369` |
| `backend/solidcraft/translators/sketch.py` | Tree inventory only | `95e4cdca36e9` |
| `backend/solidcraft/translators/sketch_features.py` | Tree inventory only | `44d1fbf2db07` |
| `backend/solidcraft/translators/sketch_pattern.py` | Tree inventory only | `4174fc14456b` |
| `backend/solidcraft/translators/transforms.py` | Tree inventory only | `2819c6c64463` |
| `backend/stub_connector.py` | Tree inventory only | `f79e954fc233` |
| `backend/transport.py` | Tree inventory only | `345517a17e46` |
| `compilation/__init__.py` | Tree inventory only | `1e23fdde5221` |
| `compilation/compiler.py` | Tree inventory only | `c3e4d087b566` |
| `compilation/loader.py` | Tree inventory only | `860f2ab3bff1` |
| `compilation/parser.py` | Tree inventory only | `29fc6ad887b4` |
| `compilation/preprocessor.py` | Tree inventory only | `7e8755efe908` |
| `compilation/root_parameter_binding.py` | Tree inventory only | `656f312352c7` |
| `forge.py` | Tree inventory only | `97b29511cc3e` |
| `frontend/__init__.py` | Tree inventory only | `78928d811c08` |
| `frontend/authoring.py` | Tree inventory only | `cf420a069bf6` |
| `frontend/axis_line.py` | Tree inventory only | `af08a9c1dbb3` |
| `frontend/bodies/__init__.py` | Tree inventory only | `3f8a419d565e` |
| `frontend/bodies/shape.py` | Tree inventory only | `41bc64212c0c` |
| `frontend/components/__init__.py` | Tree inventory only | `289c1109af38` |
| `frontend/components/component.py` | Tree inventory only | `aa6b1a00db46` |
| `frontend/components/parameters.py` | Tree inventory only | `4a2f8ddcafb6` |
| `frontend/components/properties.py` | Tree inventory only | `7ec748f3cb64` |
| `frontend/configuration.py` | Tree inventory only | `6c5997618c68` |
| `frontend/construction_plane.py` | Tree inventory only | `ac7dc5337799` |
| `frontend/coordinates.py` | Tree inventory only | `df63b86b8e95` |
| `frontend/extrusion.py` | Source read / declarations inventoried | `474b47f38b48` |
| `frontend/features/__init__.py` | Tree inventory only | `53814b0f1133` |
| `frontend/features/feature.py` | Tree inventory only | `c33e86f90aff` |
| `frontend/loft.py` | Source read / declarations inventoried | `83f3dca3dd7b` |
| `frontend/named_references.py` | Tree inventory only | `2b2af2ffe233` |
| `frontend/operations.py` | Source read / declarations inventoried | `f44b23e9ceaa` |
| `frontend/parameters/__init__.py` | Tree inventory only | `45993a2034d0` |
| `frontend/parameters/cadmath.py` | Tree inventory only | `4848e7d7e015` |
| `frontend/parameters/compensation.py` | Tree inventory only | `826dd61e6542` |
| `frontend/parameters/edits.py` | Tree inventory only | `46e42feb8582` |
| `frontend/parameters/expressions.py` | Tree inventory only | `475606f8bd29` |
| `frontend/pattern_inputs.py` | Tree inventory only | `3ed72a0a7642` |
| `frontend/presentation.py` | Tree inventory only | `0c5cc272a755` |
| `frontend/primitives2d/__init__.py` | Tree inventory only | `7a827ef3de80` |
| `frontend/primitives2d/circle.py` | Tree inventory only | `3ea38f63c4fd` |
| `frontend/primitives2d/contour.py` | Tree inventory only | `47001c91847c` |
| `frontend/primitives2d/ellipse.py` | Tree inventory only | `f2eb0e12d813` |
| `frontend/primitives2d/path.py` | Tree inventory only | `5cf896102fbc` |
| `frontend/primitives2d/path_elements.py` | Tree inventory only | `084c9c7ffe1f` |
| `frontend/primitives2d/polygon.py` | Tree inventory only | `0b199d81555c` |
| `frontend/primitives2d/rectangle.py` | Tree inventory only | `91c1f01b9e83` |
| `frontend/primitives2d/regular_polygon.py` | Tree inventory only | `577ab90a58c5` |
| `frontend/primitives2d/rounded_rectangle.py` | Tree inventory only | `a5ed9c8a522a` |
| `frontend/primitives2d/shape.py` | Source read / declarations inventoried | `09f03fa4577b` |
| `frontend/primitives2d/slot.py` | Tree inventory only | `5aa9534cffb6` |
| `frontend/primitives2d/text.py` | Tree inventory only | `8dcc69dfff7c` |
| `frontend/primitives3d/__init__.py` | Tree inventory only | `c9e072de07d4` |
| `frontend/primitives3d/box.py` | Tree inventory only | `cdd953f65e16` |
| `frontend/primitives3d/cone.py` | Tree inventory only | `ee178a98ab3a` |
| `frontend/primitives3d/cylinder.py` | Tree inventory only | `12ea32e132d6` |
| `frontend/primitives3d/hole.py` | Tree inventory only | `7031b3347384` |
| `frontend/primitives3d/plastic.py` | Tree inventory only | `82d5bc9ec145` |
| `frontend/primitives3d/sphere.py` | Tree inventory only | `4e480f32c430` |
| `frontend/primitives3d/tapered_box.py` | Tree inventory only | `2b2fde7858ee` |
| `frontend/primitives3d/torus.py` | Tree inventory only | `6f5818ba2dec` |
| `frontend/primitives3d/tube.py` | Tree inventory only | `3e4f8021eea8` |
| `frontend/provenance.py` | Tree inventory only | `b81b58174081` |
| `frontend/sketch.py` | Source read / declarations inventoried | `6dc6a392030a` |
| `frontend/transformations/__init__.py` | Tree inventory only | `e95a6e4f8d45` |
| `frontend/transformations/rotation.py` | Tree inventory only | `d932267ed23f` |
| `ir/__init__.py` | Tree inventory only | `f4bbd003dd11` |
| `ir/assembly_placement.py` | Tree inventory only | `fed793ef3f0e` |
| `ir/automatic_patterns.py` | Tree inventory only | `d98c088d0ce2` |
| `ir/component.py` | Tree inventory only | `48c0ecf10c59` |
| `ir/configuration.py` | Tree inventory only | `888bfd65b2aa` |
| `ir/construction_plane.py` | Tree inventory only | `ead13d2a4adb` |
| `ir/coordinates.py` | Tree inventory only | `dc911137c1fa` |
| `ir/dimensions.py` | Tree inventory only | `b8e505a3cf58` |
| `ir/drawing.py` | Tree inventory only | `df5b29c35236` |
| `ir/exploded_view.py` | Tree inventory only | `b995e5b315cf` |
| `ir/extrude.py` | Tree inventory only | `f34d01f17c4c` |
| `ir/loft.py` | Tree inventory only | `d7dbaa065ed7` |
| `ir/model.py` | Tree inventory only | `1597f6bbcf83` |
| `ir/operations/__init__.py` | Tree inventory only | `c8c306b5c4b1` |
| `ir/operations/history.py` | Tree inventory only | `60dfa67d7983` |
| `ir/operations/origin.py` | Tree inventory only | `84c730eb65db` |
| `ir/operations/profile.py` | Tree inventory only | `dbae1398aad8` |
| `ir/parameter.py` | Tree inventory only | `e363043a985b` |
| `ir/parameter_edits.py` | Tree inventory only | `93170d79cb49` |
| `ir/parameter_units.py` | Tree inventory only | `d22a8d611b66` |
| `ir/pattern_quantities.py` | Tree inventory only | `4abe65510acd` |
| `ir/pose.py` | Tree inventory only | `6fb319bf71d6` |
| `ir/presentation.py` | Tree inventory only | `5b942681ed60` |
| `ir/primitives2d/__init__.py` | Tree inventory only | `107aa5c2fe25` |
| `ir/primitives2d/circle.py` | Tree inventory only | `411974d1b7f2` |
| `ir/primitives2d/contour.py` | Tree inventory only | `6dfc64be0f2d` |
| `ir/primitives2d/ellipse.py` | Tree inventory only | `02e78fc09f3d` |
| `ir/primitives2d/open_chain.py` | Tree inventory only | `c9c6f18f4d1a` |
| `ir/primitives2d/profile.py` | Tree inventory only | `74e9c749192b` |
| `ir/primitives2d/rectangle.py` | Tree inventory only | `e6a3f01ef0fa` |
| `ir/primitives2d/regular_polygon.py` | Tree inventory only | `8343d22d8449` |
| `ir/primitives2d/rounded_rectangle.py` | Tree inventory only | `d5cfcd5ea98c` |
| `ir/primitives2d/slot.py` | Tree inventory only | `c66a03740f79` |
| `ir/primitives2d/text.py` | Tree inventory only | `b747a000d1b2` |
| `ir/primitives3d/__init__.py` | Tree inventory only | `e6e784f72c4b` |
| `ir/primitives3d/box.py` | Tree inventory only | `dbbf4eb87734` |
| `ir/primitives3d/cone.py` | Tree inventory only | `18ca250754ba` |
| `ir/primitives3d/cylinder.py` | Tree inventory only | `5dc66b7deee1` |
| `ir/primitives3d/hole.py` | Tree inventory only | `3197e5a54692` |
| `ir/primitives3d/plastic.py` | Tree inventory only | `7e3f925ee3e8` |
| `ir/primitives3d/primitive.py` | Tree inventory only | `dae1068b583b` |
| `ir/primitives3d/sphere.py` | Tree inventory only | `7f3a242608f9` |
| `ir/primitives3d/torus.py` | Tree inventory only | `42f868d64bf1` |
| `ir/profile_selection.py` | Tree inventory only | `66a878d2b809` |
| `ir/revolve.py` | Tree inventory only | `4ae26686c017` |
| `ir/scalar.py` | Tree inventory only | `8a42a1704f3f` |
| `ir/shape.py` | Tree inventory only | `7d694a5b9977` |
| `ir/sheet_metal.py` | Tree inventory only | `b46205b3e0c2` |
| `ir/sketch.py` | Tree inventory only | `4f518248d484` |
| `ir/sketch_dimensions.py` | Tree inventory only | `09fcd797fa8d` |
| `ir/sketch_pattern.py` | Tree inventory only | `90d62e8775cf` |
| `ir/sketch_reference.py` | Tree inventory only | `6137d4f9950b` |
| `run_log.py` | Tree inventory only | `b94baec5bd80` |
| `shared/__init__.py` | Tree inventory only | `e47a1ccbe7d0` |
| `shared/diagnostics.py` | Tree inventory only | `156e91488e81` |
| `shared/geometry/__init__.py` | Tree inventory only | `39ffebb68ce6` |
| `shared/geometry/anchor.py` | Tree inventory only | `501311a72eac` |
| `shared/geometry/anchor_frame.py` | Tree inventory only | `c22f61c1d74f` |
| `shared/geometry/axis.py` | Tree inventory only | `14087159ff38` |
| `shared/geometry/contour_reference.py` | Tree inventory only | `d844dfd97a07` |
| `shared/geometry/direction.py` | Tree inventory only | `f2dd1de5fbfd` |
| `shared/geometry/edges.py` | Tree inventory only | `04e9da1f53e1` |
| `shared/geometry/faces.py` | Tree inventory only | `68c2e687a98d` |
| `shared/geometry/frame.py` | Tree inventory only | `82c2ea55c761` |
| `shared/geometry/keep.py` | Tree inventory only | `69a5037c55ea` |
| `shared/geometry/plane.py` | Tree inventory only | `23a709284c0f` |
| `shared/geometry/rotation.py` | Tree inventory only | `2a15a352e0e2` |
| `shared/geometry/scale_pivot.py` | Tree inventory only | `813f8acfc1ed` |
| `shared/geometry/vector.py` | Tree inventory only | `cbc53aa4fb28` |
| `shared/logging.py` | Tree inventory only | `f6e72e02e1ec` |

## Inspected dependency edges

- `frontend/sketch.py`: `cbpf.frontend.authoring`, `cbpf.frontend.axis_line`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.construction_plane`, `cbpf.frontend.coordinates`, `cbpf.frontend.extrusion`, `cbpf.frontend.parameters`, `cbpf.frontend.pattern_inputs`, `cbpf.frontend.primitives2d.shape`, `cbpf.ir.construction_plane`, `cbpf.ir.extrude`, `cbpf.ir.primitives2d.contour`, `cbpf.ir.primitives2d.open_chain`, `cbpf.ir.primitives2d.profile`, `cbpf.ir.profile_selection`, `cbpf.ir.revolve`, `cbpf.ir.scalar`, `cbpf.ir.shape`, `cbpf.ir.sheet_metal`, `cbpf.ir.sketch`, `cbpf.ir.sketch_pattern`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.axis`, `cbpf.shared.geometry.direction`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.vector`.
- `frontend/primitives2d/shape.py`: `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.extrusion`, `cbpf.frontend.parameters`, `cbpf.frontend.sketch`, `cbpf.ir.extrude`, `cbpf.ir.shape`, `cbpf.ir.sketch`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.direction`.
- `frontend/extrusion.py`: `cbpf.frontend.construction_plane`, `cbpf.frontend.parameters`, `cbpf.ir.construction_plane`, `cbpf.ir.coordinates`, `cbpf.ir.extrude`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry.plane`.
- `frontend/loft.py`: `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.sketch`, `cbpf.ir.loft`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`.
- `frontend/operations.py`: `cbpf.ir.operations.history`, `cbpf.ir.shape`.

## Expanded frontend review

The [frontend source map](s185-frontend-source-map.md) covers every frontend module at `36bea7f42c9538560623d5ae6084c74eaa23d3c9` (54 modules, 63 top-level classes, 129 functions). It records actual declarations, stated responsibilities and direct imports. This is complete at frontend declaration-inventory level, not complete method-level assessment. The remaining IR, backend, compilation and shared source need the same declaration mapping and semantic review. The previous 248-file list is the immutable baseline; the candidate has 250 product Python files after the operation package migration.

## Expanded neutral IR review

The [IR source map](s185-ir-source-map.md) covers every IR module at `9ab38308679b22fe7dd3f905c479422940eff812` (52 modules, 122 top-level classes, 172 functions). It records actual declarations and direct imports. Together with the frontend map, 106 of the 250 candidate product modules have a complete declaration inventory. Semantic closure remains open; remaining 144 modules and method-level decisions still require review. The sketch operation source correction changes the mapped IR revision; the map preserves its inspected baseline rather than silently presenting the old declaration as the new class.

## Complete product declaration inventory

All 250 product Python modules have now been read for declarations, stated purpose and direct lexical CBPF imports. The frontend map is at the creation correction revision; the other maps are at the immediately following revision with unchanged product code. The subsequent sketch-operation correction is separately recorded in Change 0454.

| Area | Modules | Source map |
|---|---:|---|
| Frontend | 54 | [Frontend](s185-frontend-source-map.md) |
| Neutral IR | 52 | [IR](s185-ir-source-map.md) |
| Backend | 117 | [Backend](s185-backend-source-map.md) |
| Platform and shared | 27 | [Platform](s185-platform-source-map.md) |
| Total | 250 | 38,604 lines; 361 top-level class declarations; 588 top-level function declarations |

The declaration inventory is complete for this baseline. Method-level responsibility, dependency direction, object composition and extension behavior are not fully assessed. In particular, component/occurrence chronology and placement, reference ownership, generic backend planning versus engine-specific restrictions, and remaining concrete type decisions still require evidence. Do not use the inventory count as an architecture acceptance gate or claim that all findings are resolved.

## Subsequent inspected responsibilities (S185)

The exact full read-only run 50127189141 at b3473614 passed the
primitive and occurrence ownership corrections. The next candidate
3c11dfbc shares the operation collection contract across Shape,
Sketch and Component, and exposes independent planar operands.
The descendant 28897b33 implements the closed entity position
contract and common immutable translation used by the existing
Sketch and independent extrusion paths. These later revisions
require their own complete qualification.

A method-level review of shape.py's authored reference functions
identified the concrete rigid/Boolean/Box/Loft/Extrude dispatch and
the mixed producer-specific frame calculations in _extrusion_datum.
The correction and its preservation boundaries are specified in
Change 0454. This is separate from the still-open observed topology,
occurrence placement and solver/projection review. The previous
250-module declaration baseline remains historical evidence and
is not updated to claim method-level closure.

The authored datum correction is implemented in a prepared descendant
of 1c4e4ada. It removes the central operation-family resolver and
preserves the prior reference entry points. The existing generic
operation collection passed the complete qualification at 3c11dfbc
(run 50144850100). The sketch entity correction has a separate
typing repair and requires its own gate. Other shape reference
paths, backend topology and occurrence relative placement remain
open; this finding is not closure of R6.f.

The prepared backend section-feature correction removes duplicated
Revolve/Loft material application preflight, standalone dispatch,
projection dependency enumeration and execution binding. It retains
actual family command objects and one registry. Extrusion's existing
complex profile and reference semantics remain a separate adapter
path. This is a bounded implementation of the backend-planning
finding, not closure of every concrete planner branch.

The duplicate occurrence pose fold is replaced in a prepared revision
by one transient OwnerPoses state and operation-owned pose effects.
The backend retains its separate realization scheduling and refuses
unsupported actions. Relative datum dispatch uses the common rigid
datum operation contract. This addresses the specific duplicate
fold, not all assembly constraint or native realization semantics.
The source verification denominator remains open at method level.

The prepared driving dimension slice addresses concrete union-based
membership, central conflict rules and repeated curve-member lookup
in SketchDimensionsIR and geometric constraints. The actual solver
seed geometry eligibility, projection ownership and native constraint
binding still require separate review. No source declaration count is
treated as a measure of completed semantic review.

## R6 method-level checkpoint — 18 December

The table records inspected decision sites and their implemented
replacement, not acceptance of an entire class or source file.
All revisions below remain Draft; full test success is not a
permanent DEV integration.

| Inspected decision site | Concrete correction | Evidence or outstanding gate |
| --- | --- | --- |
| ShapeIR concrete primitive union and attachment-specific reconstruction | PrimitiveGeometryIR owns analytic support and primitive reorientation. | Full run 50127189141 at b3473614. |
| Component owner validation and serialization type cases | OccurrenceOperationIR owns participant validation and owner indices. | Full run 50127189141. |
| Shape, Sketch and Component incompatible operation views | OperationCollection supplies ordered access and exact identity lookup; solid lineage is specialized. | Full run 50144850100 at 3c11dfbc. |
| Sketch entity type union and duplicated translation | SketchEntityIR owns symbolic displacement and concrete reconstruction. | Full run 50147341135 at 1c4e4ada. |
| Central authored extrusion datum resolver | Original producer, rigid source operation and sketch own support and frame calculation. | Full run 50150199331 at 94d3657a. |
| Separate Revolve/Loft material planning and section binding | One section-feature registration and original plan object own shared lowering and ordered dependencies. | Full run 50236002792 at 6b2ee71f. |
| Relative placement and assembly planner fold the same owner poses separately | OwnerPoses holds transient exact-identity state; original occurrence and placement actions update it. | Full run 50239517202 at 3ae276d3 and 50241491755 at d713b49c. |
| SketchDimensionsIR concrete dimension union and duplicated curve-member lookup | Typed dimension owns target/unit/conflict; common reference resolver returns the original curve member. | Same gate as owner pose correction. |
| SketchDimensionsIR reconstructs concrete seed geometry; projection does not expose common operands | Original geometry and segments supply seed values; projection exposes exact source and curve. | Full run 50241491755 at d713b49c. |
| ShapeIR and Reference repeatedly classify Attachment/Alignment; those operations duplicate lineage and operands | PrimitivePlacementIR owns common references and lineage, with concrete frame calculations preserved. | Full run 50241491755 at d713b49c. |

Remaining method-level findings must be assessed against concrete
source, not inferred from this table: observed support restrictions,
shape placement and result metadata restrictions, legacy and observed
topology selection, geometric constraint binding/solver behavior,
and other planner decisions. Keep existing measured restrictions
until evidence supports a change. The original source maps remain
a historical declaration baseline; do not treat them as complete
semantic review or as a numerical architecture-closure percentage.

## Legacy pattern history checkpoint

The former concrete imports and family dispatch in legacy_pattern_history
are replaced by operation-owned LegacyPatternRole decisions. The shared
receiver walk and existing index groups are retained. The source-level
witnesses cover transparent Boolean joins and intersections, hole indices,
an unsupported legacy operation and explicit neutral participation.
This does not change exact-offset pattern eligibility or backend support.
The preceding d713b49c full Draft gate (50241491755) passed; the new
source and regression delta passed unit and source integration in run
50249251934 but failed the test-layout description gate. The missing
Given/When/Then descriptions are corrected without changing assertions.
Complete qualification remains required.

## Result reference and operation-name checkpoint

Face and Reference now use one restricted material query on ShapeIR;
the original scale, partition and joint-result diagnostics remain.
The producing operation supplies the exact name-eligible receiver
instead of ShapeIR classifying EdgeModifierIR. The owner still
validates name spelling and receiver-history uniqueness. The two
new neutral tests retain existing material and naming restrictions.
This prepared correction does not change observed face resolution or
the direct versus inherited analytic frame restrictions.

## Restricted result metadata checkpoint

ShapeIR uses one result metadata validation for scaled and partitioned
material, selected by RestrictedMaterial. The existing lineage supplies
the exact name-preserving scaled receiver; the complete and retained
partition roles require no name. The previous repeated field checks
and concrete Scale/Move/Rotate test are removed. A new source test
checks all metadata exclusions and the original diagnostic for each
result. This is a prepared descendant and requires full qualification.

The preceding reference/name candidate 4d63c330 passed 2,643 unit and
508 source integration cases in run 50249901356. Full verification
failed solely at the source organization gate and dependent CAD
evidence because a private helper preceded the public definitions.
Both private ShapeIR helpers now follow the last public method; the
existing static test is unchanged. The restricted metadata correction
is included in the prepared descendant.

## Sketch relationship curve checkpoint

The shared exact curve resolution now supplies the original curve's
relationship classification to size, angle and geometric constraint
validation. Concrete curve family imports are no longer required for
those decisions in sketch_dimensions.py. The independent compatibility
matrix includes unsupported ellipse and tangent-arc cases. Projection
source restrictions and backend solver binding remain separate.
Full qualification is outstanding for this prepared descendant.

The preceding legacy pattern-index, operation-name, result reference
and restricted metadata corrections passed the full Draft gate
50250540909 at 609c39e5 (2,644 unit, 508 source integration, 539
tooling, seven architecture and 972 SolidCraft cases). The previous
two failed gates remain in the history of Change 0454.

## Adapter receiver history checkpoint

Five separate receiver walks in shell_faces.py, pattern_sources.py
and translators/shape.py are replaced by the existing snapshot
iterator. Scale and Split share the unannotated source check. Their
supported transform and source families remain distinct SolidCraft
adapter policies. Shell source and moved-cylinder identity tests
retain the original receiver and reject tool, copy or foreign
results. No observed topology mapping is added or widened.
This prepared descendant requires complete verification.

The common sketch curve classification passed full Draft run
50252396360 at afd51005. The next adapter source correction remains
a prepared descendant; no permanent DEV acceptance is claimed.

## Removal-first correction

The adapter receiver-walk change passed full run 50253661576 at
a3f3b4b. The maintainer rejected retention of the legacy pattern path.
The earlier operation-owned legacy-role result is therefore not
accepted as closure. Change 0454 specifies deletion of the obsolete
index model, its roles, queries, serialized selector and call sites,
migration of consumers and tests, and common backend eligibility
based on the actual selected operation and command spans. This is
the next active implementation within R6; no source removal is
claimed at this documentation checkpoint.

The removal implementation at 69b4511a replaces the old path rather
than relocating it. Twelve product files change, +85/-204 before
whitespace cleanup. Legacy role, filtered index, name lookup and
singular selector fields are absent from the changed product source;
Pattern and Mirror use the same operation reference collection.
The previous direct-pattern demand flag is also removed. The
static regression checks the entire product tree for those retired
identifiers. The remaining adapter replay checks are explicit
capability constraints, not identity selection. Full qualification
and downstream consumer verification remain open.

Full Draft run 50279405402 at b95a5e5d verifies the obsolete Pattern
history and selector removal, including all eight architecture tests,
2,648 unit, 508 source integration, 539 tooling and 972 SolidCraft
cases. The next prepared descendant removes the separate
name-dependent span diagnostic and free singular/group offset helper
functions, assigning both reference queries to the existing
ShapeOperationCollection. No additional collection or history state
is introduced; full exact-head qualification of this descendant
and downstream catalog verification remain outstanding.

## Associated scale and primitive ownership checkpoint

The centralized ScalePivot geometry and transform dispatch is removed.
Move, Rotate, Scale and the symmetric primitive base supply the relative
point; Box alone supplies the material corner. The old PrimitiveIR
compatibility alias and its export are removed. Eleven neutral cases
check anchored centers, ordered transforms and unsupported sources.
The exact candidate must pass the full qualification, including saved
CAD replay. No additional public feature coverage is introduced.

## Sketch relationship operand completion

Geometric constraints implement the existing AuthoredOperationIR
operand view, derived from one ordered typed reference tuple. The
separate field called operands is removed; the serialized key stays
unchanged. Size and angle dimensions share one existing base serializer.
Three tests preserve original identity and wire order for unary, paired
and projected references. The prepared descendant awaits qualification.

Full Draft run 50285635461 at 71b55ba1 passed lint, format, types,
test contracts, eight architecture, 2,668 unit, 508 source
integration, 539 tooling and 972 SolidCraft cases, plus API evidence.
The collection-owned selectors, associated ScalePivot and primitive
alias removal are therefore verified at that revision. The prepared
constraint and named profile corrections require a separate full
run. No permanent DEV acceptance or catalog build is claimed.

## Observed edge and backend import ownership checkpoint

The prepared descendant removes duplicated edge-index and adjacency
validation from both provenance selectors and reuses a single iterator.
Five internal backend forwarding modules are deleted after inspecting
the source maps, current diff and known consumer search results. Tests
and the retained SolidCraft package facade import the core definitions
directly. The historical source map remains unchanged. Full source and
CAD verification, plus downstream checks, remain required.

Full Draft run 50287244268 at 0e05a28e passed lint, format, types,
eight architecture, 2,671 unit, 508 source integration, 539 tooling,
972 SolidCraft cases and API evidence. The sketch relationship and
mixed-profile planning corrections are verified. The backend forwarding
module removal and common provenance validation still require a
separate exact-head gate. The maintainer requested productive independent
work during qualification, including comparison with the latest SolidCraft
version; this must not interrupt the active run or silently change its
engine pin or approved API scope.

Full Draft 50289581440 at 965f45de passed all source and CAD checks
(2,685 unit, 508 source integration, 539 tooling, nine architecture,
972 SolidCraft). The final forwarding-module and observed edge-pair
cleanup is verified at this revision. Absolute placement and occurrence
datum admission still call the same restricted receiver walk twice;
the next correction removes the separate Scale helper and redundant
concrete partition checks, without changing output role identity.


## Material Move and owner admission checkpoint

The restricted-history migration and frozen MitCAD scope are included
in the current candidate. The earlier run 50325606596 was superseded
and cancelled by the next source commit. The material Move correction
at 44fa1bca removes 11 net production lines across ShapeIR, frontend
Shape and component material ownership. Retained and selected roles
reuse ordinary ordered Move construction; the role-specific owner
diagnostic is preserved without a duplicate admission condition.
Eight test cases cover both roles and both directions with literal
and symbolic displacement, exact receiver and zero-offset identity.

Draft run 50326464148 passed 2,692 unit, 508 source integration,
539 tooling and nine architecture tests, lint and type checking.
Ruff formatting failed in one file, blocking CAD execution and
observed API evidence. Apply the reported formatting diff and
qualify the new exact head. Do not claim permanent acceptance.

S184 predecessor verification: permanent run 50003789148 has
successful qualification and archive jobs. The snapshot/step0184
tag at eda3921b and accepted DEV f902da01 have identical tree
56fe6aa066b4c8b5875ab83978f632f37d057a76.

## R6 — result observation and primitive placement review (19 December)

Exact review input `de5c962a`. Shape translator `_realize_geometry`, `_CopyPlan.collect` and `_primitive_position` duplicate the AttachmentIR/AlignmentIR type pair despite the existing PrimitivePlacementIR contract. Replace the pair only where behavior is already shared; retain the AttachmentIR-specific observed support route and explicit physical primitive translation. In `results.py`, the same no-create/no-remove and exact changed-body observation is repeated across seven result families. Make the existing BodyResponse own that predicate; keep the command-specific scope, result identities, feature handle, expected document inventory and owner checks outside it. Existing `BodyExecution` owns live identity and role commits; do not merge observation and ledger state. `PlannedCommand.result_role` remains distinct from observed cardinality because a variable or terminal result can contain one body initially without satisfying stable scalar eligibility. `OccurrenceDatum` retains owner-path validation and occurrence-specific diagnostics; reference admission and authored material ownership remain open for further source review. No new public contract or backend capability.


The neutral owner also maintains three equivalent exclusive-material
closure accumulators for Joint cut, Split and Scale. Share the existing
identity accounting and closure check, keyed by RestrictedMaterial,
with both Split restrictions using the same membership set. Preserve
validation precedence, exact diagnostic codes and messages, and the
explicit paired-role admission and ownership check. OccurrenceDatum
can use the same restricted receiver classification for Joint cut as
for Scale and Split, instead of importing a concrete JointCutIR.
Verify independent equal-valued material remains admissible and exact
source reuse is refused in the same or different component owners for
all four restriction values. No additional operation or backend rule.


The test implementation `59b87352`, placement and observed-effect
correction `67900a00`, and exclusive ownership correction `78be35e9`
are on the candidate. Draft 50465366055 at `78be35e9` passed lint,
types, 2,690 unit, 516 source integration, 539 tooling and ten
architecture tests, with 61.0 s elapsed. Two Ruff format changes
blocked CAD and dependent observed API evidence. Apply exactly the
reported format diff before the full rerun. The earlier stale-base
failure 50464744016 and Markdown-only synchronization 50464918290
are not accepted qualification evidence. See #1128 for downstream
Star Knob source inspection and #1102 for the independent Pages
rendering issue.


### Remaining sketch relationship binding ownership

The executor binds driving dimensions and anchors first, then separately
binds geometric constraints against the same observed source boundaries.
Only the dimension entry validates the complete boundary inventory; the
constraint entry assumes that preceding call. Both use the same local
reference resolver. Replace the two entries with one relationship-binding
operation in the existing adapter owner. Validate original and projected
curve inventories once, then return anchors, driving dimensions and
geometric commands in their respective authored order. The executor must
still execute anchors, geometric constraints and dimensions in that order
and independently validate every returned identity and solved value.
Reject malformed boundary inventory before executing any relationship.
Do not introduce a second sketch history or an observation ledger.
Both relationship reply validators require the same nonredundant solved
state with a nonnegative integer DOF; share that predicate in the existing
owner while preserving driving expression, measured value, unit, kind,
and newly created geometric constraint checks. Existing VER/TEST IDs and
all negative matrices remain unchanged. The projection tests must prove
that missing original boundaries fail before a projected constraint binds.

Full Draft [50465618647](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50465618647) at `9548584f` passed all primary layers: 2,690 unit, 516 source integration, 539 tooling, ten architecture and 971 CAD cases (4,726), plus API evidence. CAD elapsed 228.4 s, full qualification 296.0 s, four workers and 1,061 observed CLI launches. This verifies the bounded corner/pivot persistence correction (92 fewer repeated rounds), following the earlier verified 152-round primitive correction, and the placement, observed-effect and material ownership changes. The elapsed difference from 464.6 s is observed, not a controlled attribution to these changes; the 180 s objective remains open. The next sketch relationship binding correction is implemented on this successor and awaits exact-head qualification.

### R6 — one planned restricted-material continuation

At `ed880161`, ShapeTranslator.plan_model stores Scale and retained Split
history in two parallel sets, with duplicated continuation, independent
operand and final-root validation. Use one map from exact planned result
keys to RestrictedMaterial, and the existing accepts(MaterialUse) rule.
Keep selected Split role admission (exact producer and role) separate
from the result of a Move; never register a complete partition as a
scalar result. Preserve the existing retained Move lowering flag and
command-specific diagnostics. Share the stable scalar input and owner
configuration/annotation conditions between Scale and Split; the
Scale-only per-command presentation check and Split role-output rules
remain explicit. This is planning eligibility, not another execution
ledger or an expansion of the neutral contract. Extend the existing
policy consultation regression to Scale, retained Split and selected
Split, isolating the planner from neutral ownership; verify two distinct
restricted histories and an ordinary root can coexist without leaking
state. Existing complete/retained role, scalar and saved-edit matrices
remain unchanged. No public API or MitCAD changes.


Full Draft [50466280134](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50466280134) at `ed880161` passed all primary checks, including the unified sketch relationship binding: 2,690 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases, plus API evidence. CAD 273.5 s, total 349.0 s, four workers, 1,061 CLI launches. This is the latest fully verified candidate before the planned restricted-material continuation correction. Runner elapsed time varies; the 180 s objective remains open.

Draft 50466913727 at `b799e335` passed lint, format, types and 2,692 unit cases. The new mixed-root regression constructed a literal ordered Move of a direct Box, which the existing neutral contract rejects (literal primitive displacement is placement). Correct the test to use one symbolic offset for all three roots; retain the exact plan and retained-role assertions. CAD was blocked; this run is not acceptance evidence.

### R6 — datum admission through the existing material restriction

ShapeIR still uses split_history (returning a concrete partition object)
for simple material eligibility, and explicitly tests JointCutIR and
ScaleIR when resolving authored datums. SplitIR and ScaleIR also repeat
the concrete Joint/partition source check. Use RestrictedMaterial for
these decisions, including the direct scaled center/orientation refusal;
retain the existing distinction between direct scaled geometry and a
rigid transform of it. Rotation continues to reject partition history;
origin coordinates remain available for Scale. A complete partition and
its selected roles still have no scalar datum. The neutral construction
check continues to admit a Scale source for Split; owner/planner scope
validation is unchanged. Keep split_history only where its returned
exact SplitIR/SplitSideIR identity is used (role registration and owner
serialization), not for a boolean classification. SolidCraft still
owns measured Box/relative-Move eligibility and distinct role lowering.
Verify with a neutral operation declaring the same restriction without
inheriting a concrete Split or Joint type; existing physical cases,
error codes, direct/continued datum behavior and serialization remain.

Absolute primitive positioning also walks BodyMoveIR.source directly.
Reuse ShapeOperationCollection.snapshots and the declared MOVE lineage
instead of a second concrete receiver traversal. Stop at the first other
operation or continuity boundary. Retain the constructor anchor,
symbolic offset and exact receiver; an independently implemented neutral
MOVE provides a substitution witness. For retained Split, only the
owner-local position precondition is distinct: use the same transform
lowering call as ordinary Move.

Full Draft [50467076980](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50467076980) at `9160518c` passed 2,693 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,729), plus API evidence. CAD 234.5 s, total 298.3 s, four workers and 1,061 CLI launches. This verifies the shared planned restriction map, stable-scalar/owner eligibility and the corrected mixed-root regression. The 180 s objective remains open. The next candidate removes concrete result-type admission in ShapeIR, shares retained Move lowering and reuses the operation collection for absolute primitive positioning; it requires fresh exact-head qualification.

Draft 50467675647 at `fb897141` passed lint, types, 2,697 unit, 516 source integration, 539 tooling and ten architecture tests. One Ruff formatting change in the independent Move regression blocked CAD and observed API evidence (51.8 s). Apply its exact reported diff. The architecture diagrams have also been reconciled with the actual BooleanIR base, Lineage use and restricted result semantics, PlannedCommand fixed keys and material demands, BodyResponse, ValidatedTransition and BodyExecution. No production change is needed for the format failure.

### R6 — command-owned result semantics and primitive lowering

At `59a7c0f`, PlannedCommand derives result_role by enumerating five
analytic primitive commands, Combine, Split, Pattern and Remove. Move
these command-dependent decisions to the existing Command contract;
fixed-participant and independent-text results remain plan metadata.
Pattern also owns its complete-set demand. Preserve the existing role
strings, list inspection behavior and exact operand keys. Observed
cardinality and command-specific response validation remain independent.

Box, Cylinder, Cone, Sphere and Torus duplicate body binding, creation
versus Boolean target selection, command construction and operation
validation. Use one PrimitiveCommand owner for these fields, with each
concrete primitive supplying only its geometric parameters and command
name. Box retains its optional creation feature name. The existing
BodyCommand can supply the identical optional-target binding shared
by the five primitives and Move; commands with different admission or
diagnostics retain their overrides. Keep all dataclass constructors,
wire keys, error text and physical capability checks unchanged. Verify
all five primitive families over new/join/cut/intersect, missing target,
invalid operation, tool rejection and immutable rebinding. Prove the
planner delegates result classification to the command using an
independent command witness. No frontend or neutral IR changes.

Full Draft [50467858840](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50467858840) at `59a7c0f` passed 2,697 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,733), plus API evidence. CAD 293.8 s, total 375.8 s, four workers and 1,061 CLI launches. This verifies the common datum admission, positioning traversal and retained Move lowering. Runner variation remains significant; the 180 s objective is open. The next candidate delegates planned result role and material demand to commands, shares primitive serialization and optional target binding, and adds six unit cases; exact-head qualification is required.

### R6 — one source-result lifetime declaration

At `62beb2d6`, the planner's _available and three parts of
validate_transition independently recognize CopyBodyCommand and
MirrorCommand as exceptions to target consumption. Both operations
create an independent material result; the source remains live under
its original logical key. Feature mirror and regular Move instead
advance the receiver's logical result, even if its physical body name
is unchanged. Use one declaration on Command for this distinction.
Retain separate exact creation effects, copy-name checking, required
feature identities, owner observation, tool and fixed-participant
consumption, and the dependent mirror removal check. Verify the same
source-result lifetime through planned availability, observed transition
and BodyExecution commits for both existing independent producers.
No change to the authored operation contract or CAD command payloads.

Draft 50468544127 at `62beb2d6` passed lint, format, types, 2,703 unit, 516 source integration and 539 tooling cases. The exact layer dependency test found the new direct Command import in plan.py. Replace the former package/concrete command dependency permissions with the direct common command owner; no layer boundary is relaxed. CAD and observed API evidence were blocked. The source-result lifetime correction follows this candidate and needs full qualification.

### R6 — one planned receiver history traversal

At `5af960de`, authored_source_path and resolve_feature_spans traverse
the same scalar planned target history separately. The former stops
when the exact authored ShapeIR is found; the latter collects all
ancestor indices, without cycle detection. Both need the same ordered
receiver path, not tool, fixed-participant or selected role paths.
Reuse one iterator in plan.py, preserving lazy termination at an exact
authored result, the role boundary and existing diagnostics. Reject a
cyclic path during complete span validation rather than hang. Use the
existing plan owner; do not introduce a graph, secondary history or
new public contract. Test exact identity (including equal independent
shapes), ordered spans, nonreceiver operands, selected role boundary
and malformed cyclic history with an independent plan fixture.

The Boolean translator still enumerates AttachmentIR and AlignmentIR
in the join receiver ordering and direct primitive application checks.
These are the same PrimitivePlacementIR eligibility paths already
corrected in ShapeTranslator. Use the existing common type in both
places; retain AttachmentIR's exact observed-support check. The
explicit registered primitive translator remains responsible for
physical capability; no new placement or Boolean operation is admitted
merely by declaring the common neutral contract. Existing direct and
applied primitive plans are the regression witnesses.

Full Draft [50468838552](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50468838552) at `5af960de` passed 2,705 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,741), plus API evidence. CAD 281.3 s, total 366.4 s, four workers and 1,061 CLI launches. This verifies common primitive serialization and binding, command-owned result role and material demand, and shared logical source-result lifetime. The exact dependency correction is accepted by the existing static gate. The successor shares planned scalar receiver traversal and the remaining two Boolean primitive-placement classifications; exact-head qualification is required.

Exact catalog DEV `df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1`: 152/152 model CBPF Python files inspected; zero retired identifiers, removed backend import paths or direct neutral IR import statements matching the review patterns, no fetch failures. Source compatibility is not physical downstream qualification. Catalog verification/build tooling and actual model migration remain separate.

### Remaining ownership decisions and consumer source review

The 76 model verification Python files and 33 catalog build source
files at catalog DEV `df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1`
were also inspected against the same retired history identifiers,
backend paths and direct neutral IR import patterns. All 109 reads
succeeded without matches. Combined with the 152 model source files,
261 files were inspected. No catalog source was edited, built or
published. This is not a full consumer acceptance run.

The owner serialization review retains one owner-local producer index
map in component.py. SplitSideIR exposes its exact producer and role;
material_ownership validates distinct sibling roles and the same owner
using exact identity. _shape_role_dict serializes the original subtree
once per root and _bind_role_payload binds its existing serialized
producer field. The latter follows the concrete BodyMoveIR payload
because ordered relative Move is the only supported continuation of a
selected side; this is schema handling rather than a second material
eligibility policy. The existing test_role_identity_and_serialization,
test_role_parameter_dependencies, test_invalid_role_ownership and
test_role_serialization_reuses_source_payload cover this distinction.
No generalized serializer or new role representation is necessary.

The remaining concrete checks in PlannedCommand.bind_material are
for the actual fixed extrusion and complete-set pattern binding
contracts. They preserve exact keys and observed material demands;
command-owned role/demand classification is already verified. The
Boolean historical-cap and composed-cut checks still describe the
supported physical source families; do not broaden them into general
lineage admission without measured evidence. Independent response
checks remain necessary, even though commands declare intended result
semantics. These are retained boundaries, not claims that all backend
combinations are supported.

The remaining exit evidence is the final exact candidate qualification,
actual downstream catalog execution/migration (including the Star Knob
lower rings and the documented upper-grip limitation), final source
and diagram reconciliation, and controlled Ready/DEV/permanent/archive
acceptance. The performance target remains open and no qualification
gate is weakened.

Full Draft [50469791008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50469791008) at `bd9a9136` passed 2,708 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,744), plus API evidence. CAD 284.6 s, total 365.6 s, four workers and 1,061 CLI launches. This verifies the common planned receiver traversal and remaining Boolean primitive placement reuse. No product or test changes follow this exact verified revision in the documentation checkpoint. The 180 s objective remains open.

## R6 final bounded review for Ready

The [catalog diagnostic PR #587](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/587) ran at exact catalog head `214d58b6421235ce98ad50b89559831ff0eeaa00`, pinning S185 `bd9a91366df1961bf03a8c7ba3d79631c7ea80e8` and SolidCraft 0.61.0. [Run 50471002480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50471002480) selected one owner and both Star Knob variants in full mode. The only model changes were names on the three existing profile segments and replacement of two lower coordinate picks by Edges.between. No verification source, dimensions, tolerances or command counts changed.

| Variant | Expected volume (mm³) | Observed (mm³) | Absolute limit (mm³) | Saved edits | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| Standard | 41762.777833 | 41762.777833 | 0.05 | 12 | Pass |
| Luxury | 41629.367913 | 41629.299111 | 0.10 | 0 (not established) | Nominal pass |

Both nominal geometry checks used the existing 0.0001 mm dimensional limit. Both drawings were exported. Standard's six relief axes, bevel, stem, bore and independent volume were checked after all saved edits, including restoration. CAD build and verification took 20.99 s with two workers and four process starts; the total build pipeline took 34.55 s. These are catalog timings, not library qualification timings. Luxury retains its known upper-grip saved-edit limitation and existing independent nominal tolerance. The diagnostic was closed without merging and [issue #586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/586) was closed with evidence. No permanent catalog pin, model or published output changed. The actual consumer migration is proven for the two lower selectors within these bounds; catalog adoption remains an independent delivery after library acceptance.

The full product diff from DEV `24f83b73` to verified `bd9a9136` is 83 paths, +3,227/-2,362 (net +865); five forwarding modules are deleted. The common history contract grows by 207 lines, while ShapeIR loses 206, the frontend Shape loses 31, the Boolean translator loses 41 and the plan owner loses 23. Named edge mapping grows by 142 lines for the actual Revolve behavior. The five analytic primitive commands collectively lose 67 lines; the common command owner grows by 66 including result/demand contracts. The figures diagnose responsibility placement, not a line-count acceptance criterion. No retired source path or selector remains in active source and tests under the exact architecture checks. The final class diagrams retain the distinctions between authored operation, explicit output role, observed body and feature identity, and owner-specific physical capability. The remaining command-specific fixed/set bindings and observed validation are deliberate and have independent tests. Do not claim that every possible operation composition or all backend capabilities are supported. Ready qualification and permanent archive remain required.
