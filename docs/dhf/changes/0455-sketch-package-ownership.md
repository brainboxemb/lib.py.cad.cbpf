# Change 0455 — Sketch package ownership

**Status:** Proposed  
**Category:** Internal architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`

## 1. Problem and objective

[frontend/sketch.py](../../../src/cbpf/frontend/sketch.py) contains five classes in 675 lines. It combines sketch construction, active sketch state, open chains, patterns and profile selection. Other frontend modules import its private context variable and diagnostic function. Consequently, a planar primitive depends on the implementation of the entire Sketch module to determine whether it belongs to a sketch.

The objective is to give these responsibilities explicit owners in a `frontend/sketches` package and remove the dependency on private sketch context state. A Sketch owns planar geometry and operations; it is not itself a planar primitive.

## 2. Design

### 2.1 Module ownership

```text
frontend/
  sketches/
    __init__.py
    sketch.py
    scope.py
    chain.py
    pattern.py
```

| Module | Responsibility |
| --- | --- |
| sketch.py | Sketch construction, entity and operation registration, completion and modeling methods. |
| scope.py | The single active sketch context, access to that context and its diagnostic. |
| chain.py | SketchChain and OpenSketchChain: construction and use of an open geometric chain. |
| pattern.py | SketchPattern and SketchProfileSelection: references to repeated geometry and selection of generated profiles. |

The five classes retain their existing roles. SketchProfileSelection belongs with SketchPattern because it is a value returned by select() and exclude(), with no independent construction or processing responsibility. A separate selection.py would add a module boundary without an independent owner.

Sketch controls entry, completion and restoration of its context. The scope module owns the existing ContextVar and provides access without exposing the variable to planar primitives. The package initializer does not eagerly import Sketch when a caller only needs the scope module.

### 2.2 Class diagram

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

### 2.3 Dependencies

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
    Sketch --> Creation["Existing solid creation and extrusion"]
    Chain --> Creation
    Sketch --> IR["Neutral IR"]
    Chain --> IR
    Pattern --> IR
```

The diagram shows eager module dependencies. Chain and pattern handles reference their Sketch owner through type annotations and existing object references, without importing the concrete class at runtime. Sketch retains the deferred Shape2D import required for the existing runtime pattern-source type check. The body facade also retains deferred imports where it must recognize a concrete Sketch or OpenSketchChain.

### 2.4 Sketch lifecycle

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

## 3. Impact analysis

### 3.1 Definitions

| Current definitions | Target owner | Effect |
| --- | --- | --- |
| Sketch.__init__, __enter__, __exit__, to_ir | sketch.py | Retain construction, support validation, completion and root registration. Replace direct ContextVar access with the scope interface. |
| Sketch.chain, line | sketch.py | Retain construction of an owned chain; import chain classes from chain.py. |
| Sketch.extrude, revolve, sheet_metal | sketch.py | Retain public modeling methods, source validation and calls to the existing creation functions. |
| Sketch.linear_pattern, rectangular_pattern, circular_pattern, mirror, _pattern_source, _add_pattern | sketch.py | Retain pattern authoring, source checks and ordered operation registration. Import the pattern handle from pattern.py. |
| Sketch._append, _replace_entity, _move | sketch.py | Retain entity index, ownership and translation behavior; use the scope interface where required. |
| SketchChain.__init__, line_to, tangent_arc_to, finish, _require_active | chain.py | Move chain construction and completion with the existing validation. |
| OpenSketchChain.contour_flange | chain.py | Retain the completed-chain identity check and solid creation. |
| SketchPattern.select, exclude; SketchProfileSelection | pattern.py | Move the two handles together; retain owner, index and selection values. |
| _ACTIVE, active_sketch, _scope_error | scope.py | Move the existing context and diagnostic. Callers use the context query rather than accessing the ContextVar. |
| _pattern_direction | sketch.py | Retain the local direction conversion used by linear_pattern. |

### 3.2 Import sites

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

### 3.3 Open design questions

| Question | Reason |
| --- | --- |
| Exact scope access interface | Entry and restoration need to retain the original ContextVar token without exposing mutable scope state to unrelated callers. |
| Final registration failure | Sketch assigns its completed IR before calling register(); the behavior if registration raises requires a specific review. |
| Sheet rule construction | Sketch.sheet_metal and OpenSketchChain.contour_flange both construct a SheetRuleIR. The existing operation owners must be compared before deciding whether this is duplicated policy or ordinary construction. |
| References outside inspected product callers | Test imports, API source metadata, examples, tooling and catalog source have not yet been exhaustively checked for the removed module path. Their migration impact is not yet established. |

## 4. Architecture consistency

The [software architecture](../architecture/software-architecture.md) was compared with the inspected frontend and IR sources.

| Architecture section | Finding |
| --- | --- |
| [2. Package boundaries](../architecture/software-architecture.md#2-package-boundaries) | The frontend depends on IR and shared geometry. Sketch's current owner relationships were missing; the companion architecture document now describes them in [2.4](../architecture/software-architecture.md#24-sketch-ownership-current-implementation). |
| [7.1 Cross-domain ownership comparison](../architecture/software-architecture.md#cross-domain-ownership-comparison) | SketchIR and SketchOperationIR describe neutral entity and operation ownership, not frontend module organization. The proposed structure preserves these contracts. |
| [7.2 Frontend solid creation](../architecture/software-architecture.md#72-frontend-solid-creation-and-operation-ownership) | Sketch and Shape2D share extrusion construction. Sheet and contour flange call create_solid, which delegates to the existing material application transaction. These paths are retained. |
| [8. Source organization](../architecture/software-architecture.md#8-source-organization-improvement-program) | Sketch's combined responsibilities and private context dependency are now explicitly identified as outstanding structural defects. |

Section 2.4 describes the current implementation until the proposed package is implemented. The target module and class ownership in this Change then replace that description.

## 5. Acceptance and verification

The following cases establish the expected behavior of the relocated classes. The references identify existing tests; they are not results of this Change.

| Acceptance criterion | Test reference |
| --- | --- |
| Sketch entities are registered once, retain their index and move within their owner. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`, `test_invalid_entity_does_not_register`; [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`, `test_independent_rectangle_move_retains_corner_dependency`. |
| Exceptions restore the active sketch; nested and reused contexts are rejected. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_context_restored_on_error`, `test_sketch_collects_each_entity_once`. |
| An unfinished chain cannot create a completed sketch; completion retains the original chain and parameters. | [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_open_chain_must_finish_and_remain_open`, `test_open_chain_consumption_and_symbolic_identity`. Explicit assertions for scope restoration and absence of a registered root after unfinished-chain exit are not present in the inspected case. |
| Pattern handles refer to the correct sketch and earlier local operation; selection preserves the exact owner and grid indices. | [test_sketch_patterns.py](../../../tests/unit/test_sketch_patterns.py): `TEST-SKPAT-GRID-COUNT`, `TEST-SKPAT-CHAIN-SOURCE`; [test_sketch_pattern_validation.py](../../../tests/unit/frontend/test_sketch_pattern_validation.py): `TEST-SKPAT-INVALID-OWNER`; [test_profile_selection.py](../../../tests/unit/test_profile_selection.py): `TEST-PROFSEL-GRID-INTENT`, `TEST-PROFSEL-FOREIGN-GRID`; [test_profile_selection_validation.py](../../../tests/unit/frontend/test_profile_selection_validation.py): `TEST-PROFSEL-INVALID-GRID`. |
| Extrusion, Revolve, Loft and sheet creation retain original sources and root consumption. | [test_parametric_sketch.py](../../../tests/unit/test_parametric_sketch.py): `test_script_retains_planar_dimensions_and_extrusion`; [test_revolve.py](../../../tests/unit/test_revolve.py): `TEST-REVOLVE-INTENT`; [test_loft.py](../../../tests/unit/test_loft.py): `TEST-LOFT-INTENT`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_sheet_base_replaces_sketch_root`, `test_fold_line_consumes_exact_sketch_and_sheet_roots`, `test_sheet_path_flange_consumes_owned_chain`. |
| Public Sketch imports and source compilation remain compatible. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`. Coverage of the identity of all five public exports remains to be established. |
| The old module is absent; the active context has one owner; planar primitives do not import its private state; scope and handle modules have no eager reverse import of Sketch. | [test_architecture.py](../../../tests/static/test_architecture.py): `test_layer_dependencies`, `test_package_dependency_boundaries`. These checks require the revised dependency map and a specific assertion for the removed module and scope boundary. |

Existing geometry regression references: [sketch patterns and mirror](../../../tests/integration/forge/test_sketch_patterns_native.py) (`TEST-SKPAT-NATIVE-SAVED-EXAMPLES`, `TEST-SKPAT-NATIVE-QUADRANTS`), [sheet metal](../../../tests/integration/forge/test_sheet_metal_native.py) (`TEST-SC-SHEET-BLANK-EDIT`, `TEST-SC-SHEET-CONTOUR-EDIT`), [Revolve](../../../tests/integration/forge/test_revolve_native.py) (`TEST-SC-REVOLVE-SAVED-EDIT`), [named revolved edges](../../../tests/integration/forge/test_public_revolved_edges.py) (`TEST-REVOLVE-NAMED-RINGS`) and [Loft](../../../tests/integration/forge/test_loft_native.py) (`TEST-SC-LOFT-SAVED-EDIT`).

The change is accepted when the implemented class and module responsibilities match Section 2, the identified imports are migrated, and the behavior and dependency checks above pass. The open design questions in Section 3.3 remain unresolved at this proposal stage.
