# S185 — Platform and shared source map

Source baseline: `9ab38308679b22fe7dd3f905c479422940eff812`.

This map inventories declarations, quoted module purposes and direct lexical imports from CBPF. It is not a completed semantic review. Line counts are descriptive, not quality targets. Nested declarations and dynamic imports are not counted.

| Modules | Lines | Top-level classes | Top-level functions |
|---:|---:|---:|---:|
| 27 | 2853 | 23 | 41 |

## Observed responsibilities and remaining review

- The Forge application facade coordinates compilation and execution. Review delegation and lifecycle ownership; keep the trusted Python parser, loader, preprocessing and root parameter binding distinct from CAD modeling objects.
- Shared geometry contains value objects, frame and vector math, plane and direction definitions, and reference vocabulary. Keep it independent of frontend, neutral IR and backend packages. The frontend axis-line dependency on revolution intent remains a reference-ownership review item.
- Package exports and compatibility paths are public-boundary responsibilities. Check import identities and actual consumers before relocations. Diagnostics and logging should remain independent of operation-specific policy.

## Declarations

| Module | Lines | Existing module description | Classes and bases | Functions |
|---|---:|---|---|---|
| `__init__.py` | 209 | Backend-independent Python CAD interface. | — | — |
| `__main__.py` | 126 | Load or execute a Python model file. | — | `main` |
| `compilation/__init__.py` | 1 | Compile trusted Python model source into neutral intent. | — | — |
| `compilation/compiler.py` | 314 | Compile trusted Forge model sources independently of application I/O. | — | `compile_model_source`, `_compile`, `_validate_edit_scope`, `_drawings`, `_source_line`, `_diagnostic` |
| `compilation/loader.py` | 190 | Execute one trusted model script with scoped automatic parameter binding. | `WarningSink(Protocol)`, `LoadedSource` | `load_source`, `load_source_bytes` |
| `compilation/parser.py` | 256 | Parse trusted Python model source without executing it. | — | `parse_model`, `parse_model_bytes`, `parameter_candidates`, `dimensioned_constant_candidates`, `root_function_call`, `root_component_call`, `imported_root_calls`, `explicit_instance_root_calls`, `module_writes`, `_import_base_name`, `_root_base_call`, `_root_call`, `_component_decorator` |
| `compilation/preprocessor.py` | 69 | Prepare automatic parameter bindings without executing model code. | — | `preprocess_model` |
| `compilation/root_parameter_binding.py` | 61 | Bind only the explicitly selected function-root signature. | — | `bind_root_arguments`, `is_imported_root_function`, `register_declaration` |
| `forge.py` | 504 | Top-level Forge application. | `Forge` | — |
| `run_log.py` | 75 | Own one opt-in Forge logging session and its diagnostic files. | `RunLog`, `_FileHandler(logging.FileHandler)` | — |
| `shared/__init__.py` | 1 | Shared backend-neutral contracts and geometric values. | — | — |
| `shared/diagnostics.py` | 78 | Structured diagnostics for Python, CLI and future MCP consumers. | `ForgeError(Exception)` | `invalid_dimension` |
| `shared/geometry/__init__.py` | 12 | Shared backend-neutral geometric value types. | — | — |
| `shared/geometry/anchor.py` | 68 | Named selectors for the bounds of oriented geometry. | `Anchor(str, Enum)` | — |
| `shared/geometry/anchor_frame.py` | 50 | Explicit component-local attachment frames. | `AnchorFrame` | `invalid_joint` |
| `shared/geometry/axis.py` | 26 | Principal Cartesian axis selectors. | `Axis(str, Enum)` | — |
| `shared/geometry/contour_reference.py` | 21 | Typed, backend-independent authored contour references. | `VertexReference`, `SegmentReference` | — |
| `shared/geometry/direction.py` | 11 | Direction of extrusion relative to the authored sketch normal. | `Direction(str, Enum)` | — |
| `shared/geometry/edges.py` | 333 | Owner-local edge selectors without native topology identities. | `Edges` | — |
| `shared/geometry/faces.py` | 53 | Cardinal and explicit shell-relative planar surface selectors. | `Faces(Enum)` | `shell_selector` |
| `shared/geometry/frame.py` | 102 | Internal Cartesian frame mathematics for object-owned datums. | `Frame` | `add`, `sub`, `scale`, `dot`, `cross` |
| `shared/geometry/keep.py` | 11 | Oriented material retention relative to a partition plane. | `Keep(str, Enum)` | — |
| `shared/geometry/plane.py` | 99 | Named, right-handed sketch planes and immutable authored transformations. | `ScalarExpression(Protocol)`, `Plane(str, Enum)`, `ConstructionPlane` | `standard_frame`, `_invalid_plane` |
| `shared/geometry/rotation.py` | 42 | Shared rigid rotation mathematics; no modeling or backend dependencies. | — | `about_point`, `rotation_matrix`, `multiply`, `_trig` |
| `shared/geometry/scale_pivot.py` | 48 | Receiver-relative point selectors for material scaling. | `ScalePivot` | — |
| `shared/geometry/vector.py` | 55 | Immutable Cartesian vector values. | `Vector` | — |
| `shared/logging.py` | 38 | Small optional logger contract, without requiring standalone OS modules. | `Logger(Protocol)`, `_SilentLogger` | `get_logger` |

## Direct CBPF imports

- `__init__.py`: `cbpf.frontend`, `cbpf.frontend.axis_line`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.components.component`, `cbpf.frontend.components.properties`, `cbpf.frontend.features.feature`, `cbpf.frontend.operations.extrusion`, `cbpf.frontend.operations.loft`, `cbpf.frontend.parameters`, `cbpf.frontend.parameters.compensation`, `cbpf.frontend.presentation`, `cbpf.frontend.primitives3d`, `cbpf.frontend.primitives3d.plastic`, `cbpf.ir.component`, `cbpf.ir.drawing`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`, `cbpf.shared.geometry`, `cbpf.shared.geometry.anchor_frame`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.scale_pivot`.
- `__main__.py`: `cbpf.backend.solidcraft`, `cbpf.forge`, `cbpf.shared.diagnostics`.
- `compilation/__init__.py`: —.
- `compilation/compiler.py`: `cbpf.compilation.loader`, `cbpf.frontend.authoring`, `cbpf.frontend.bodies.shape`, `cbpf.frontend.components.component`, `cbpf.frontend.parameters`, `cbpf.frontend.primitives2d.shape`, `cbpf.frontend.sketch`, `cbpf.ir.component`, `cbpf.ir.drawing`, `cbpf.ir.exploded_view`, `cbpf.ir.model`, `cbpf.ir.parameter`, `cbpf.ir.parameter_edits`, `cbpf.ir.parameter_units`, `cbpf.ir.shape`, `cbpf.shared.diagnostics`.
- `compilation/loader.py`: `cbpf.compilation.parser`, `cbpf.compilation.preprocessor`, `cbpf.compilation.root_parameter_binding`, `cbpf.frontend.components.parameters`, `cbpf.frontend.parameters`, `cbpf.ir.model`, `cbpf.ir.parameter`, `cbpf.shared.diagnostics`.
- `compilation/parser.py`: `cbpf.ir.parameter`, `cbpf.shared.diagnostics`.
- `compilation/preprocessor.py`: `cbpf.compilation.parser`.
- `compilation/root_parameter_binding.py`: `cbpf.frontend.parameters`, `cbpf.ir.parameter`, `cbpf.shared.diagnostics`.
- `forge.py`: `cbpf.backend`, `cbpf.compilation.compiler`, `cbpf.ir.model`, `cbpf.run_log`, `cbpf.shared.diagnostics`, `cbpf.shared.logging`.
- `run_log.py`: `cbpf.shared.diagnostics`.
- `shared/__init__.py`: —.
- `shared/diagnostics.py`: —.
- `shared/geometry/__init__.py`: `cbpf.shared.geometry.anchor`, `cbpf.shared.geometry.axis`, `cbpf.shared.geometry.direction`, `cbpf.shared.geometry.edges`, `cbpf.shared.geometry.faces`, `cbpf.shared.geometry.keep`, `cbpf.shared.geometry.plane`, `cbpf.shared.geometry.vector`.
- `shared/geometry/anchor.py`: `cbpf.shared.diagnostics`.
- `shared/geometry/anchor_frame.py`: `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`.
- `shared/geometry/axis.py`: `cbpf.shared.geometry.vector`.
- `shared/geometry/contour_reference.py`: —.
- `shared/geometry/direction.py`: —.
- `shared/geometry/edges.py`: `cbpf.shared.diagnostics`, `cbpf.shared.geometry.anchor`, `cbpf.shared.geometry.axis`, `cbpf.shared.geometry.contour_reference`, `cbpf.shared.geometry.faces`, `cbpf.shared.geometry.vector`.
- `shared/geometry/faces.py`: —.
- `shared/geometry/frame.py`: —.
- `shared/geometry/keep.py`: —.
- `shared/geometry/plane.py`: `cbpf.shared.diagnostics`, `cbpf.shared.geometry.frame`.
- `shared/geometry/rotation.py`: —.
- `shared/geometry/scale_pivot.py`: `cbpf.shared.diagnostics`, `cbpf.shared.geometry.anchor`.
- `shared/geometry/vector.py`: `cbpf.shared.diagnostics`.
- `shared/logging.py`: —.
