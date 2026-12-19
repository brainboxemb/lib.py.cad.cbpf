# Change 0455 — Sketch package ownership

**Status:** Proposed  
**Category:** Internal architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`

## 1. Problem and objective

[frontend/sketch.py](../../../src/cbpf/frontend/sketch.py) contains five classes in 675 lines. It combines sketch construction, active sketch state, open chains, patterns and profile selection. Other frontend modules import its private context variable and diagnostic function. Consequently, a planar primitive depends on the implementation of the entire Sketch module to determine whether it belongs to a sketch.

The objective is to give these responsibilities explicit owners in a `frontend/sketches` package and remove the dependency on private sketch context state. A Sketch owns planar geometry and operations; it is not itself a planar primitive.

## 2. Object responsibilities

### 2.1 Reference implementations

The following source implementations illustrate where authoring, geometry and operation-specific logic reside. Their geometry representations are different from CBPF's IR; the comparison concerns responsibility, not backend compatibility.

| Implementation | Source observation | Design implication for CBPF |
| --- | --- | --- |
| build123d | [BuildSketch](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_sketch.py) holds local sketch geometry and pending edges. Its base [Builder](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_common.py) supplies common builder context; [BuildPart](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_part.py) holds part-specific state. [Sketch operations](https://github.com/gumyr/build123d/blob/dev/src/build123d/operations_sketch.py) and [part operations](https://github.com/gumyr/build123d/blob/dev/src/build123d/operations_part.py) implement their own operations. | Separate ownership of the authored object from operation-specific construction. A common builder base is not required merely because two objects use context managers. |
| CadQuery | [Sketch](https://github.com/CadQuery/cadquery/blob/master/cadquery/sketch.py) owns faces, edges, selection, tags and constraints. Its solve method invokes a sketch solver. [Workplane](https://github.com/CadQuery/cadquery/blob/master/cadquery/cq.py) places sketches and provides extrusion and revolution. | Sketch-local relationships belong to Sketch; a solid-producing operation consumes a sketch. CBPF retains relationships for later execution rather than solving them in its frontend. |
| PythonSCAD | [PyOpenSCADObject](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/pyopenscad.h) holds an AbstractNode. [Primitive construction](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/py_primitives.cc) creates primitive nodes; [extrusion construction](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/py_extrude.cc) creates an extrusion node with the input geometry as a child. | Keep an operation's source and parameters in the operation node. A fluent method does not require the receiver to implement operation construction. |

The build123d and CadQuery links refer to their development branches inspected for this comparison. PythonSCAD is linked to the inspected commit. No runtime tests of these libraries were performed.

### 2.2 Sketch contract

| Responsibility | Owner | Current CBPF representation |
| --- | --- | --- |
| Sketch name and local support, position and orientation | Sketch | name, plane, offset, origin and rotation |
| Ordered 2D entities and their local identity | Sketch | SketchEntityIR values and entity indices |
| Register and modify owned entities while the sketch is active | Sketch | _append, _replace_entity, _move |
| Open chain construction | SketchChain, owned by Sketch | ordered points and segments, completed OpenChainIR |
| Ordered sketch operations and exact source addresses | Sketch | SketchOperationIR collection, PatternSourceIR |
| Operation-specific arguments and IR construction | Relevant operation implementation | RectangularPatternIR, CircularPatternIR and SketchMirrorIR for existing sketch operations |
| Select generated profiles | SketchPattern and SketchProfileSelection | PatternProfileSelectionIR, exact owning Sketch |
| Complete and expose sketch definition | Sketch | to_ir returns the same completed SketchIR; it does not translate CAD commands |
| Model/component ownership and registration | Existing authoring.py | require_owned, register and owner scope |
| Execute geometry, resolve observed topology or solve relationships | Execution layer | Not a frontend responsibility |

The neutral SketchIR also supports dimensions, geometric relationships and projections. These belong to the sketch domain, but the inspected frontend does not expose a general public authoring API for them. Offset, sketch fillet and chamfer are not introduced by this design.

Sketch knows which entities and operations belong to it. It does not need to understand each operation's construction algorithm. For a sketch pattern, Sketch resolves the source identity and registers the resulting operation; the operation-specific implementation normalizes arguments and constructs the typed IR. This distinction also applies to solid-producing operations, which use a completed SketchIR but do not become part of the sketch's operation collection.

### 2.3 Relationship to Shape and Component

| Responsibility | Sketch | Shape | Component |
| --- | --- | --- | --- |
| Authored result | Completed SketchIR | ShapeIR | ComponentIR |
| Construction state | Mutable local entities and operations until completion | Immutable material snapshots; operations create a result | Local root collection until completion |
| Context lifetime | Single active sketch; no nested sketch | No builder context | Nested owner collection, with parent restoration |
| Local identity | Entity and earlier sketch operation index | Exact material result and receiver history | Definition, occurrence and placement identity |
| Operation ownership | Sketch-local operation collection | Material-producing or modifying operation | Occurrence and placement operations |
| Common owner services | require_owned and register | require_owned, register and atomic material commit | collect_component, register and shared owner records |

[authoring.py](../../../src/cbpf/frontend/authoring.py) already implements root ownership and registration for the model and components. The active sketch is a different context: it identifies the recipient of a planar entity, not a component's independent root collection. These two contexts must cooperate, but merging their state or introducing a general Builder base would obscure their distinct semantics. Shape has no context lifecycle to share. Retain the existing authoring services and isolate the sketch-specific context.

### 2.4 Operation boundary

| Public entry | Operation-specific owner | Result and ownership |
| --- | --- | --- |
| Sketch.linear_pattern, rectangular_pattern, circular_pattern, mirror | sketches/pattern.py constructs the corresponding existing sketch operation IR; reuse rectangular_inputs and scalar conversion | Sketch registers that exact operation and returns its local handle |
| Sketch.extrude and Shape2D.extrude | operations/extrusion.py | ExtrudeIR retains the input; existing create_solid transaction returns Shape |
| Sketch.revolve | operations/revolve.py (proposed) | RevolveIR retains the completed sketch and axis; existing create_solid returns Shape |
| Sketch.sheet_metal and OpenSketchChain.contour_flange | operations/sheet_metal.py (proposed) | SheetBaseIR or SheetContourFlangeIR retains the exact sketch and rule; existing create_solid returns Shape |
| Loft | operations/loft.py | LoftIR retains ordered sketch sections; existing create_solid returns Shape |

The public methods remain convenient entry points. They delegate operation-specific input conversion, rather than implement it. There is no second frontend operation object: the existing IR operation is the authored definition. The source handle is retained for root consumption by the existing material transaction. A method that produces a Shape must not append its operation to SketchIR.patterns.

```mermaid
flowchart LR
    Entity["Shape2D"] -->|register local entity| Sketch["Sketch"]
    Sketch -->|resolve local source| Pattern["Sketch operation construction"]
    Pattern -->|typed operation| Sketch
    Sketch -->|complete| SketchIR["SketchIR"]
    SketchIR -->|source| SolidOp["Solid operation construction"]
    SolidOp -->|ExtrudeIR / RevolveIR / Sheet IR| Create["create_solid"]
    Create -->|existing material transaction| Shape["Shape"]
```

The proposed separation is about code ownership, not new public functions or a new inheritance hierarchy.

## 3. Design

### 3.1 Module ownership

```text
frontend/
  sketches/
    __init__.py
    sketch.py
    scope.py
    chain.py
    pattern.py
  operations/
    extrusion.py
    revolve.py
    sheet_metal.py
    loft.py
    creation.py
```

Only the affected operation modules are shown.

| Module | Responsibility |
| --- | --- |
| sketches/sketch.py | Sketch construction, local identity, entity and operation registration, completion and public entry methods. |
| scope.py | The single active sketch context, access to that context and its diagnostic. |
| chain.py | SketchChain and OpenSketchChain: construction and use of an open geometric chain. |
| sketches/pattern.py | Sketch-specific operation construction, SketchPattern and SketchProfileSelection. |
| operations/revolve.py | Convert public axis/angle arguments into RevolveIR and delegate solid creation. |
| operations/sheet_metal.py | Construct SheetRuleIR and sheet creation operations from their supplied sources; delegate solid creation. |

The five classes retain their existing roles. SketchProfileSelection belongs with SketchPattern because it is a value returned by select() and exclude(), with no independent construction or processing responsibility. A separate selection.py would add a module boundary without an independent owner.

Sketch controls entry, completion and restoration of its context. The scope module owns the existing ContextVar and provides access without exposing the variable to planar primitives. The package initializer does not eagerly import Sketch when a caller only needs the scope module.

### 3.2 Class diagram

The class diagram describes the target frontend model. Object references between Sketch and its handles are intentional; they do not require reciprocal runtime module imports. The neutral SketchIR model remains unchanged.

```mermaid
classDiagram
direction TB
class Sketch {
    -_entities
    -_patterns
    -_intent : SketchIR
    -_chain : SketchChain
    +chain()
    +line()
    +extrude()
    +revolve()
    +sheet_metal()
    +linear_pattern()
    +rectangular_pattern()
    +circular_pattern()
    +mirror()
    +to_ir()
}
class SketchChain {
    -_owner : Sketch
    -_points
    -_segments
    -_intent : OpenChainIR
    +line_to()
    +tangent_arc_to()
    +finish()
}
class OpenSketchChain {
    -_owner : Sketch
    -_intent : OpenChainIR
    +contour_flange()
}
class SketchPattern {
    -_owner : Sketch
    -_index : int
    +select()
    +exclude()
}
class SketchProfileSelection {
    -_owner : Sketch
    -_intent : PatternProfileSelectionIR
}
class Shape2D {
    -_owner : Sketch
    -_index : int
    +move()
    +extrude()
    +to_ir()
}
class SketchIR
class OpenChainIR
class PatternProfileSelectionIR
class SketchEntityIR
class SketchOperationIR
class Shape
note for Sketch "sketches/sketch.py"
note for SketchChain "sketches/chain.py"
note for OpenSketchChain "sketches/chain.py"
note for SketchPattern "sketches/pattern.py"
note for SketchProfileSelection "sketches/pattern.py"
note for Shape2D "primitives2d/shape.py"
Sketch --> "0..1" SketchChain : current builder
SketchChain --> "1" Sketch : owner
SketchChain --> "0..1" OpenChainIR : completed chain
SketchChain ..> OpenSketchChain : creates
OpenSketchChain --> "1" Sketch : owner
OpenSketchChain --> "1" OpenChainIR : same completed chain
Sketch ..> SketchPattern : creates
SketchPattern --> "1" Sketch : owner
SketchPattern ..> SketchProfileSelection : creates
SketchProfileSelection --> "1" Sketch : owner
SketchProfileSelection --> "1" PatternProfileSelectionIR
Shape2D --> "0..1" Sketch : owner
Sketch --> "0..*" SketchEntityIR : ordered entities
Sketch --> "0..*" SketchOperationIR : ordered patterns
Sketch --> "0..1" SketchIR : completed sketch
Sketch ..> Shape : creates solid
OpenSketchChain ..> Shape : creates flange
```

### 3.3 Dependencies

```mermaid
flowchart TD
    Facade["Public exports"] --> Sketch["sketch.py"]
    Facade --> Chain["chain.py"]
    Facade --> Pattern["pattern.py"]
    Sketch --> Scope["scope.py"]
    Sketch --> Chain
    Sketch --> Pattern
    Chain --> Scope
    Planar["Shape2D and planar primitives"] --> Scope
    Component["Component authoring"] --> Scope
    Sketch --> SolidOps["Extrude / Revolve / Sheet operations"]
    Chain --> SolidOps
    SolidOps --> Creation["Existing solid creation"]
    SolidOps --> IR
    Sketch --> IR["Neutral IR"]
    Chain --> IR
    Pattern --> IR
```

The diagram shows eager module dependencies. Chain and pattern handles reference their Sketch owner through type annotations and existing object references, without importing the concrete class at runtime. Sketch retains the deferred Shape2D import required for the existing runtime pattern-source type check. The body facade also retains deferred imports where it must recognize a concrete Sketch or OpenSketchChain.

### 3.4 Sketch lifecycle

```mermaid
flowchart TD
    Enter["Enter Sketch"] --> Check{"Unused sketch, no active scope and owned support?"}
    Check -->|No| Reject["Reject without changing scope"]
    Check -->|Yes| Set["Set active sketch and retain reset token"]
    Set --> Work["Collect entities and operations or an open chain"]
    Work --> Exit{"Normal exit and complete chain?"}
    Exit -->|No| Restore["Restore previous scope"]
    Exit -->|Yes| Freeze["Construct immutable SketchIR"]
    Freeze -->|Valid| Register["Register completed sketch"]
    Freeze -->|Invalid| Restore
    Register --> Restore
```

The scope is restored even if the body of the context or sketch completion raises an exception. Independent planar geometry remains independent outside a sketch; geometry registered with a sketch retains its local entity index. Extrude, Revolve and sheet creation consume the original completed sketch through the existing solid creation paths.

## 4. Impact analysis

### 4.1 Definitions

| Current definitions | Target owner | Effect |
| --- | --- | --- |
| Sketch.__init__, __enter__, __exit__, to_ir | sketch.py | Retain construction, support validation, completion and root registration. Replace direct ContextVar access with the scope interface. |
| Sketch.chain, line | sketch.py | Retain construction of an owned chain; import chain classes from chain.py. |
| Sketch.extrude, revolve, sheet_metal | sketch.py; operations/extrusion.py, revolve.py, sheet_metal.py | Retain public methods and exact source ownership; move operation-specific construction out of Sketch. Extrude already delegates its IR construction. |
| Sketch.linear_pattern, rectangular_pattern, circular_pattern, mirror | sketch.py; sketches/pattern.py | Keep public entry methods; move argument conversion and typed operation construction to pattern.py. |
| Sketch._pattern_source, _add_pattern | sketch.py | Retain exact source checks and ordered operation registration. |
| Sketch._append, _replace_entity, _move | sketch.py | Retain entity index, ownership and translation behavior; use the scope interface where required. |
| SketchChain.__init__, line_to, tangent_arc_to, finish, _require_active | chain.py | Move chain construction and completion with the existing validation. |
| OpenSketchChain.contour_flange | chain.py; operations/sheet_metal.py | Retain the exact completed-chain check; delegate rule and operation construction. |
| SketchPattern.select, exclude; SketchProfileSelection | pattern.py | Move the two handles together; retain owner, index and selection values. |
| _ACTIVE, active_sketch, _scope_error | scope.py | Move the existing context and diagnostic. Callers use the context query rather than accessing the ContextVar. |
| _pattern_direction | sketches/pattern.py | Move local pattern direction conversion with its caller. |

### 4.2 Import sites

Ten actual product callers of the old module were identified in the inspected source.

| Existing caller (under src/cbpf) | Dependency after migration |
| --- | --- |
| frontend/__init__.py | Export the five classes directly from sketch.py, chain.py and pattern.py. |
| compilation/compiler.py; frontend/operations/loft.py | sketches/sketch.py |
| frontend/components/component.py; frontend/primitives2d/text.py | sketches/scope.py |
| frontend/primitives2d/shape.py; frontend/primitives2d/contour.py | sketches/scope.py; replace private context access. |
| frontend/bodies/shape.py | sketches/sketch.py and sketches/chain.py |
| frontend/primitives3d/tapered_box.py; frontend/primitives3d/tube.py | sketches/sketch.py |

The architecture dependency inventory also permits the old import from forge.py, but the inspected module does not use it.

The affected internal module path `cbpf.frontend.sketch` is removed. Public imports from `cbpf` and `cbpf.frontend` retain the same five class exports and signatures. No change to neutral serialization, geometric behavior or diagnostic codes is proposed.

### 4.3 Open design questions

| Question | Reason |
| --- | --- |
| Exact scope access interface | Entry and restoration need to retain the original ContextVar token without exposing mutable scope state to unrelated callers. |
| Final registration failure | Sketch assigns its completed IR before calling register(); the behavior if registration raises requires a specific review. |
| Sheet rule construction | Both creation paths construct the same SheetRuleIR fields. The proposed sheet operation module owns that conversion; confirm exact diagnostic behavior and whether an existing conversion can be reused. |
| References outside inspected product callers | Test imports, API source metadata, examples, tooling and catalog source have not yet been exhaustively checked for the removed module path. Their migration impact is not yet established. |

## 5. Architecture consistency

The [software architecture](../architecture/software-architecture.md) was compared with the inspected frontend and IR sources.

| Architecture section | Finding |
| --- | --- |
| [2. Package boundaries](../architecture/software-architecture.md#2-package-boundaries) | The frontend depends on IR and shared geometry. Sketch's current owner relationships were missing; the companion architecture document now describes them in [2.4](../architecture/software-architecture.md#24-sketch-ownership-current-implementation). |
| [7.1 Cross-domain ownership comparison](../architecture/software-architecture.md#cross-domain-ownership-comparison) | SketchIR and SketchOperationIR describe neutral entity and operation ownership, not frontend module organization. The proposed structure preserves these contracts. |
| [7.2 Frontend solid creation](../architecture/software-architecture.md#72-frontend-solid-creation-and-operation-ownership) | Sketch and Shape2D share extrusion construction. Sheet and contour flange call create_solid, which delegates to the existing material application transaction. The common commit path is retained; the proposed Revolve and sheet operation owners remove construction logic from the Sketch classes. |
| [8. Source organization](../architecture/software-architecture.md#8-source-organization-improvement-program) | Sketch's combined responsibilities and private context dependency are now explicitly identified as outstanding structural defects. |

Section 2.4 describes the current implementation until the proposed package is implemented. The target module and class ownership in this Change then replace that description.

## 6. Acceptance and verification

The following cases establish the expected behavior of the relocated classes. The references identify existing tests; they are not results of this Change.

| Acceptance criterion | Test reference |
| --- | --- |
| Sketch entities are registered once, retain their index and move within their owner. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`, `test_invalid_entity_does_not_register`; [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`, `test_independent_rectangle_move_retains_corner_dependency`. |
| Exceptions restore the active sketch; nested and reused contexts are rejected. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_context_restored_on_error`, `test_sketch_collects_each_entity_once`. |
| An unfinished chain cannot create a completed sketch; completion retains the original chain and parameters. | [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_open_chain_must_finish_and_remain_open`, `test_open_chain_consumption_and_symbolic_identity`. Explicit assertions for scope restoration and absence of a registered root after unfinished-chain exit are not present in the inspected case. |
| Pattern handles refer to the correct sketch and earlier local operation; selection preserves the exact owner and grid indices. | [test_sketch_patterns.py](../../../tests/unit/test_sketch_patterns.py): `TEST-SKPAT-GRID-COUNT`, `TEST-SKPAT-CHAIN-SOURCE`; [test_sketch_pattern_validation.py](../../../tests/unit/frontend/test_sketch_pattern_validation.py): `TEST-SKPAT-INVALID-OWNER`; [test_profile_selection.py](../../../tests/unit/test_profile_selection.py): `TEST-PROFSEL-GRID-INTENT`, `TEST-PROFSEL-FOREIGN-GRID`; [test_profile_selection_validation.py](../../../tests/unit/frontend/test_profile_selection_validation.py): `TEST-PROFSEL-INVALID-GRID`. |
| Extrusion, Revolve, Loft and sheet creation retain original sources and root consumption. | [test_parametric_sketch.py](../../../tests/unit/test_parametric_sketch.py): `test_script_retains_planar_dimensions_and_extrusion`; [test_revolve.py](../../../tests/unit/test_revolve.py): `TEST-REVOLVE-INTENT`; [test_loft.py](../../../tests/unit/test_loft.py): `TEST-LOFT-INTENT`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_sheet_base_replaces_sketch_root`, `test_fold_line_consumes_exact_sketch_and_sheet_roots`, `test_sheet_path_flange_consumes_owned_chain`. |
| Public Sketch imports and source compilation remain compatible. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`. Coverage of the identity of all five public exports remains to be established. |
| Solid operation construction is outside Sketch and OpenSketchChain; local pattern construction is outside the Sketch class while ownership and registration remain in it. | Existing extrusion, Revolve, pattern and sheet cases above verify behavior. A source-level dependency check and review of the construction sites verify the new ownership. |
| The old module is absent; the active context has one owner; planar primitives do not import its private state; scope and handle modules have no eager reverse import of Sketch. | [test_architecture.py](../../../tests/static/test_architecture.py): `test_layer_dependencies`, `test_package_dependency_boundaries`. These checks require the revised dependency map and a specific assertion for the removed module and scope boundary. |

Existing geometry regression references: [sketch patterns and mirror](../../../tests/integration/forge/test_sketch_patterns_native.py) (`TEST-SKPAT-NATIVE-SAVED-EXAMPLES`, `TEST-SKPAT-NATIVE-QUADRANTS`), [sheet metal](../../../tests/integration/forge/test_sheet_metal_native.py) (`TEST-SC-SHEET-BLANK-EDIT`, `TEST-SC-SHEET-CONTOUR-EDIT`), [Revolve](../../../tests/integration/forge/test_revolve_native.py) (`TEST-SC-REVOLVE-SAVED-EDIT`), [named revolved edges](../../../tests/integration/forge/test_public_revolved_edges.py) (`TEST-REVOLVE-NAMED-RINGS`) and [Loft](../../../tests/integration/forge/test_loft_native.py) (`TEST-SC-LOFT-SAVED-EDIT`).

The change is accepted when the implemented class and module responsibilities match Sections 2 and 3, the identified imports are migrated, and the behavior and dependency checks above pass. The open design questions in Section 4.3 remain unresolved at this proposal stage.
