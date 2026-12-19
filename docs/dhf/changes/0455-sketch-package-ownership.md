# Change 0455 — Common shape model and Sketch ownership

**Status:** Proposed  
**Category:** Architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`

## 1. Problem and objective

The frontend currently has three unrelated geometry classes: Shape2D, Sketch and Shape (which represents 3D geometry). The compiler recognizes all three separately. Extrusion already accepts both a planar profile and a completed sketch, but the common source contract is not expressed in the frontend class model.

[Sketch](../../../src/cbpf/frontend/sketch.py) additionally contains open-path construction, pattern handles and operation-specific input conversion. The 675-line module exposes its private context state to planar primitives. Moving these classes into a Sketch package would preserve the underlying duplication of responsibilities.

The objective is a common Shape model with Shape2D and Shape3D as its geometric domains. Sketch is a specialization of Shape2D. Paths, operation construction and result references have owners independent of Sketch where their semantics permit reuse.

## 2. Reference implementations

| Source | Relevant design | Application to CBPF |
| --- | --- | --- |
| build123d [shape_core.py](https://build123d.readthedocs.io/en/v0.13.0/_modules/topology/shape_core.html), [composite.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/topology/composite.py) | Shape is the topology base; Curve, Sketch and Part are dimension-specific Compound subclasses. | Use a common geometry contract, without copying the kernel-backed topology hierarchy. CBPF retains Shape2D and Shape3D terminology. |
| build123d [operations_generic.py](https://build123d.readthedocs.io/en/stable/_modules/operations_generic.html), [build_sketch.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_sketch.py) | Shared operation entry points dispatch to appropriate geometric behavior. BuildSketch manages authoring separately from the result. | Keep reusable operation construction separate from the Sketch context. Do not equate dimension-specific algorithms. |
| CadQuery [shapes.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/occ_impl/shapes.py), [cq.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/cq.py) | A geometry hierarchy is separate from the Workplane interface and Sketch. | Geometry identity and authoring scope are distinct responsibilities. |
| PythonSCAD [pyopenscad.h](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/pyopenscad.h), [py_extrude.cc](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/py_extrude.cc) | The Python object holds an AbstractNode; extrusion constructs a new operation node containing its source. | Retain the original typed IR as the operation definition. No second frontend operation graph is necessary. |

The libraries do not share CBPF's deferred, editable model representation. In particular build123d Curve is topologically 1D; Shape2D in CBPF means planar authored geometry and can contain curves as well as closed regions. The comparison is of source responsibilities, not geometric equivalence.

## 3. Object model

### 3.1 Class responsibilities

| Object | Responsibility | IR |
| --- | --- | --- |
| Shape | Common contract for authored geometry, including retrieval of its typed IR. No registration side effects, coordinate assumptions or material operations in its base constructor. | Concrete subtype's IR |
| Shape2D | Planar geometry contract; common input to supported planar-source operations. Distinguish a path from a closed material profile. | ProfileIR or SketchIR in the current model |
| Profile2D (proposed internal owner) | Concrete planar value or sketch-owned entity handle. Contains the existing primitive registration, local index, movement and planar Boolean behavior where applicable. | ProfileIR |
| Sketch | Named planar composition on a workplane. Owns ordered entities, local operation identity, relationships, and context lifetime. | SketchIR |
| Shape3D | Authored solid geometry, including the existing material receiver, result identity, history and body composition. | ShapeIR |
| Component | Owns independent solids and component placements. Assembly composition is not material Boolean composition. | ComponentIR |

Profile2D is a proposed internal implementation name, not a new public modeling API. The existing concrete Shape2D implementation cannot be used unchanged as Sketch's base: its constructor registers one primitive and its to_ir method returns a profile entity. The shared Shape2D base must not perform either action.

The Shape base is useful because the compiler can identify authored geometry through one contract. It need not contain a method simply because two subtypes have methods with the same name.

```mermaid
classDiagram
direction TB
class Shape {
    <<abstract>>
    +to_ir()
}
class Shape2D {
    <<abstract>>
    +to_ir()
}
class Profile2D {
    -_entity
    -_owner
    -_index
    +move()
    +extrude()
}
class Sketch {
    -_entities
    -_operations
    -_intent
    +to_ir()
    +__enter__()
    +__exit__()
}
class Shape3D {
    -_intent
    +to_ir()
    +move()
    +rotate()
}
class Path2D
class Circle2D
class Rectangle2D
class Box
class Cylinder
class Component
class Occurrence
class SketchIR
class ProfileIR
class ShapeIR
Shape <|-- Shape2D
Shape <|-- Shape3D
Shape2D <|-- Profile2D
Shape2D <|-- Sketch
Profile2D <|-- Circle2D
Profile2D <|-- Rectangle2D
Profile2D <|-- Path2D
Shape3D <|-- Box
Shape3D <|-- Cylinder
Profile2D --> "0..1" Sketch : exact local owner
Component --> "0..*" Shape3D : local solids
Component --> "0..*" Occurrence : local placements
Occurrence ..> Component : definition
Profile2D ..> ProfileIR : exposes
Sketch ..> SketchIR : exposes
Shape3D ..> ShapeIR : exposes
```

The Profile2D owner link represents the existing entity handle. Sketch stores typed IR values, not a duplicate collection of handles. Path2D in this diagram refers to the current closed-profile API. Its relationship to open paths requires the path design in Section 4.2.

### 3.2 Common and specialized operations

| Operation or capability | Common rule | Domain-specific behavior |
| --- | --- | --- |
| to_ir | Shape exposes its authored definition. Repeated reads preserve existing object identity semantics. | ProfileIR, SketchIR and ShapeIR remain distinct types. |
| Move, rotate, scale | Shared argument conversion and coordinate rules where equivalent. | Planar entity moves, sketch frame placement, solid transformations and component occurrence placement have different results. |
| Mirror and pattern | Shared parameter conversion, original-inclusive counts, spacing/extent and source identity rules where equivalent. | 2D entity copies, solid body or applied feature copies, linked occurrence copies. |
| Boolean | Join, cut and intersect are material operations. | Closed planar regions and solid material require different IR. A Sketch context is not itself a Boolean material expression. |
| Extrude | One operation construction from a supported closed planar source. | Sketch plane, selected profiles and extent restrictions are retained. |
| Revolve, Loft, sheet creation | Operation owns its source and parameters and creates a Shape3D. | Each operation retains its actual admissible source geometry. |
| Context management | Existing model-owner services in authoring.py. | Sketch collects entities; Component collects independent roots; Shape3D has no builder context. |

A shared contract does not add unsupported operations to a class. Current signatures and behavior determine the first migration. No default methods that merely raise unsupported-operation errors are needed in Shape.

### 3.3 IR relationship

The existing IR already has a common operation model. [AuthoredOperationIR, OperandCollection and OperationCollection](../../../src/cbpf/ir/operations/history.py) describe original operands and ordered operation identity. ProfileIR, SketchOperationIR and solid OperationIR use that contract.

```mermaid
classDiagram
class AuthoredOperationIR {
    <<abstract>>
    +operands()
}
class ProfileIR
class SketchEntityIR
class SketchOperationIR
class OperationIR
class SketchIR
class ShapeIR
class OperationCollection
class OperandCollection
AuthoredOperationIR <|-- ProfileIR
ProfileIR <|-- SketchEntityIR
AuthoredOperationIR <|-- SketchOperationIR
AuthoredOperationIR <|-- OperationIR
AuthoredOperationIR ..> OperandCollection
SketchIR --> "0..*" SketchEntityIR
SketchIR --> "0..*" SketchOperationIR
SketchIR ..> OperationCollection
ShapeIR --> OperationIR
ShapeIR ..> OperationCollection
```

The frontend hierarchy does not require the IR classes to inherit from one another. SketchIR is a collection of authored geometry and operations; ProfileIR is a planar material expression. An IR restructuring requires a separate demonstrated benefit. The first proposed change preserves serialized IR and the exact operation operands.

### 3.4 Frontend and backend boundary

The frontend shape hierarchy describes authoring, not executed geometry. [compiler.py](../../../src/cbpf/compilation/compiler.py) collects the completed definitions into ModelIR. The existing [Backend](../../../src/cbpf/backend/core/contracts.py) contract accepts ModelIR and returns Design, containing observed execution identities. The backend does not receive frontend Shape instances.

```mermaid
flowchart TD
    subgraph Frontend
        P["Profile2D"] -->|to_ir| PI["ProfileIR"]
        S["Sketch"] -->|to_ir| SI["SketchIR"]
        B["Shape3D"] -->|to_ir| BI["ShapeIR"]
    end
    PI --> M["ModelIR"]
    SI --> M
    BI --> M
    M --> BC["Backend.execute"]
    BC --> SC["SolidCraftBackend"]
    SC --> ST["SketchTranslator / SketchExecutor"]
    SC --> BT["ShapeTranslator / SolidExecutor"]
    BT --> ET["ExtrudeTranslator"]
    ET --> ST
    ST --> Runtime["SolidCraft commands / runtime"]
    BT --> Runtime
    Runtime --> D["Design: observed result identities"]
```

| Frontend | Neutral representation | Existing SolidCraft execution path |
| --- | --- | --- |
| Profile2D (e.g. Circle2D) | ProfileIR subtype | As an extrusion source, ExtrudeTranslator constructs the required sketch plan. An independent ProfileIR root is currently rejected. |
| Sketch | SketchIR | SketchTranslator creates the sketch and translates entities and sketch operations; SketchExecutor realizes the plan. |
| Shape3D (currently Shape) | ShapeIR containing its producing OperationIR | ShapeTranslator plans the operation dependencies; SolidExecutor executes the plan. |
| Component | ComponentIR | AssemblyExecutor realizes definitions, solids and occurrences. |

[ExtrudeTranslator.translate](../../../src/cbpf/backend/solidcraft/translators/extrude.py) already accepts either ProfileIR or SketchIR through ExtrudeIR.source. An explicit SketchIR is retained; a planar expression is lowered to a sketch on Plane.XY with selected boundaries. This is a SolidCraft realization choice, not a reason to require an explicit frontend Sketch for every planar shape.

The common frontend Shape and Shape2D contracts do not imply a corresponding backend class hierarchy or a universal backend geometry object. The first migration leaves the IR schema, operation identities, backend contract, translators and executors unchanged. Any proposed common IR path or operation representation must subsequently demonstrate its effect on all relevant translation and execution consumers. A frontend abstraction must not silently expand the backend's accepted geometry.

The direct-IR [extrusion planning tests](../../../tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py) and [extrusion integration tests](../../../tests/integration/forge/test_extrude_native.py) provide execution-side regression evidence. Frontend [profile tests](../../../tests/unit/test_profiles.py) and [sketch context tests](../../../tests/unit/test_sketch_context.py) establish distinct authoring semantics. Compare compiled intent before and after the migration, including original source identity, and retain the independent backend regression cases.

### 3.5 Model construction (Builder proposal)

#### One model, one definition of each authored object

The IR is the authoritative model representation. Frontend objects are handles that expose modeling operations and refer to authored IR; they are not a second geometry or operation tree. Construction creates IR directly as the Python model runs. to_ir() returns the existing completed definition, rather than translating a separate frontend graph.

The existing Shape.to_ir() already follows this rule. The current issue is not that all frontend objects are a second model, but that several objects also implement IR construction and retain overlapping authoring state.

| Existing source | Current state or construction | Target responsibility |
| --- | --- | --- |
| [Box.__init__](../../../src/cbpf/frontend/primitives3d/box.py) | Converts dimensions and constructs BoxIR inside ShapeIR. | Typed primitive construction returns the completed IR directly. The public Box exposes the resulting handle. |
| [Shape2D](../../../src/cbpf/frontend/primitives2d/shape.py) | Stores _entity even when _owner and _index locate the same entity in Sketch._entities. move updates both references. | A standalone profile holds its IR; an owned profile resolves its current IR through the owning sketch collection. Do not retain a second mutable slot for the same entity. |
| [Contour2D](../../../src/cbpf/frontend/primitives2d/contour.py) | copy, mirror and named vertex/segment queries read _entity directly; mirror updates both slots. | Use the same current-entity lookup for all operations and inspections. Preserve active-scope inspection, copying, semantic names and post-completion reads. |
| [Sketch](../../../src/cbpf/frontend/sketch.py) | Holds workplane arguments, lists of typed entities/operations, an open-chain builder and the completed SketchIR. | A temporary sketch construction scope collects typed IR values. Completion freezes them into SketchIR and transfers authority to that definition. Retain owner/index handles, not a second editable geometry collection. |
| [SketchChain](../../../src/cbpf/frontend/sketch.py) | Collects typed points and segments, freezes OpenChainIR, returns a handle to that same completed chain. | Shared path construction; preserve a single authoritative path after completion. |
| [Component](../../../src/cbpf/frontend/components/component.py) | Collects independent roots through authoring.py and builds ComponentIR; retains configuration, edit and presentation declarations. | Reuse the root scope; assemble the completed definition from those exact IR objects. Model-level declarations remain typed until incorporated into ModelIR. Do not create another component hierarchy. |
| [Shape](../../../src/cbpf/frontend/bodies/shape.py) | Holds completed ShapeIR; _commit_application prepares exact intermediate and final results and commits their ownership. | Retain immutable operation snapshots and the existing atomic commit as the construction mechanism. |
| [compiler.py](../../../src/cbpf/compilation/compiler.py) | Selects model roots and gathers typed final-model declarations into ModelIR. | Assemble ModelIR from existing references; do not walk and translate a frontend geometry tree. |

An owner-local index or an authoring root is a reference, not a competing model. An earlier immutable ShapeIR retained by a later operation is part of the authored history, not a duplicate representation. Temporary lists of typed IR objects are necessary during an unfinished sketch or path; they must not remain an independent editable model after completion. This does not require globally interning IR or making all values mutable.

#### Builder contract

| Concern | Responsible owner |
| --- | --- |
| Public operation name, arguments, chaining and result handle | Frontend |
| Public-to-neutral argument conversion, reference resolution and construction of typed IR | Model construction (Builder responsibility) |
| Current roots, exact source ownership, feature capture and atomic registration | Existing authoring and commit services used by construction |
| Neutral data fields, invariants, operation relationships and serialization | IR |
| Collection of final roots and model-level declarations | Compiler |
| Runtime capability, CAD command translation and observed geometry | Backend |

A primitive constructor provides its dimensions once. A geometry method provides its source handle and typed operation arguments once. Construction owns the choice and composition of IR classes; the frontend does not assemble nested IR nodes as arguments to a nominal builder. IR constructors still enforce neutral invariants because direct IR consumers must receive the same validation.

The Builder does not perform CAD computation or decide how SolidCraft realizes a profile. It is an internal frontend responsibility, not a second backend and not a persistent intermediary data model.

```mermaid
flowchart LR
    API["Public Shape handle"] -->|typed operation request| Build["Model construction"]
    API -->|reference to existing definition| IR["Authoritative typed IR"]
    Build -->|create new IR or complete draft| IR
    Build -->|atomic registration| Owners["Existing authoring scope"]
    Owners -->|references to selected roots| Compiler["Compiler"]
    Compiler --> Model["ModelIR"]
    IR -->|same IR objects| Model
    Model --> Backend["Backend"]
```

#### Construction forms

| Form | Advantage | Risk or limitation |
| --- | --- | --- |
| One Builder class containing all primitive, sketch, solid and component operations | One visible entry point. | No common instance state for all those operations; likely replaces the current large Sketch and Shape classes with a large dispatcher and broad imports. |
| A family of builders derived from a common Builder base | May share lifecycle and commit behavior where those contracts genuinely match. | Primitive construction has no open scope; sketch entity collection is not component root collection. Inheritance can create unsupported methods or duplicate authoring state. |
| Typed construction functions, using a stateful scope only where required | Reuses existing operation-specific functions and authoring services; makes the lifetime of mutable state explicit. | Requires consistent entry points and a clear result/commit boundary. |

The working proposal is the third form, with shared context or construction classes only when their state and lifecycle are demonstrated to be equivalent. This is not a decision to expose a public Builder or create a class per operation. The existing functions create_extrusion and create_solid already demonstrate immediate construction. Existing sketch/path scopes demonstrate where temporary state is useful. Compare those implementations before settling module names or introducing a new base class.

#### Worked example: sketch, circle and extrusion

```python
with Sketch("Plate") as sketch:
    circle = Circle2D(d=20)
    circle.move(x=5)

body = sketch.extrude(10)
```

| Action | Construction | Authoritative result |
| --- | --- | --- |
| Enter Sketch | Open the local sketch construction scope with its plane and name. | Temporary collection of typed IR values, not a frontend geometry tree. |
| Construct Circle2D | Convert the diameter and append Circle2DIR once. Return an owner/index handle. | Entity at that index in the open sketch collection. |
| Move circle | Resolve the existing entity by owner/index, construct its translated IR and replace that slot. | Updated IR at the same local address. |
| Exit Sketch | Construct SketchIR from the completed collection and register its handle. | SketchIR, with no second editable collection. The entity handle resolves the corresponding completed entity. |
| Extrude | Validate the completed source and operation arguments, create ExtrudeIR referring to that exact SketchIR, wrap in ShapeIR and commit the material result. | ShapeIR containing ExtrudeIR and its original source. |
| Compile | Select registered roots and assemble ModelIR. | ModelIR containing the same ShapeIR object, with dependencies retained. |

```mermaid
sequenceDiagram
    participant U as Python model
    participant H as Frontend handles
    participant B as Construction
    participant S as Authoring scope
    participant I as IR
    U->>H: Circle2D(d=20)
    H->>B: create circle
    B->>I: construct Circle2DIR
    B->>S: append entity
    B-->>H: owner and index
    U->>H: move(x=5)
    H->>B: move owned entity
    B->>S: resolve and replace same slot
    U->>H: exit Sketch
    H->>B: complete sketch
    B->>I: construct SketchIR
    B->>S: register completed sketch
    U->>H: extrude(10)
    H->>B: extrude source and arguments
    B->>I: ExtrudeIR and ShapeIR
    B->>S: commit result, consume sketch root
    B-->>H: completed solid handle
```

The example is an existing public modeling sequence. The proposed internal calls are illustrative, not new API signatures. Independent Circle2D construction follows the same primitive conversion but retains its own IR and registers an independent root. Its move returns a new planar expression; an owned circle move retains its handle and local index. These are different existing semantics, not two copies of the same model.

#### Result construction and lifetime

Construction of a solid must remain one atomic operation: prepare and validate the neutral definition, allocate the appropriate result handle, preserve feature identity and register consumed and produced roots. A shared builder must not register an IR root and then independently register a frontend root. Reuse the current _commit_application and atomic_registration semantics. The exact allocation interface must avoid a circular dependency between public geometry types and operation construction; a small result factory or existing deferred type access can be considered after tracing the current callers.

The Sketch completion path currently assigns _intent before calling register. The target must publish the completed definition only when final validation and registration succeed, or roll back both. A failed operation must not leave a completed handle, alter the prior model or leak an active scope. This is a proposed invariant; the current registration-failure case still needs a focused test.

## 4. Design and reuse

### 4.1 Geometry ownership

```text
frontend/
  shapes/
    shape.py
    shape2d.py
    shape3d.py
    sketch.py
  primitives2d/
  primitives3d/
  operations/
  components/
  authoring.py
```

The tree shows the principal owners, not a complete migration of the frontend. The existing concrete 3D Shape implementation becomes Shape3D. The shared Shape2D contract and its current profile implementation can reside together in shape2d.py until an independent responsibility warrants another module. Sketch keeps the only sketch-specific context. A context-only import must not load the complete geometry implementation through a package initializer.

Shape2D owns the common planar source abstraction. Sketch exposes its context and relationship API; model construction owns the creation, mutation and completion of its typed IR collection. The concrete profile handle delegates registration and transformation to the relevant construction owner. Existing [authoring.py](../../../src/cbpf/frontend/authoring.py) owns model/component root registration and cross-component identity. A shared model-construction owner may use these services; it must not replace them with a second ownership ledger.

### 4.2 Paths

The existing code has two construction paths:

| Source | Current behavior | Common responsibility |
| --- | --- | --- |
| [Path2D](../../../src/cbpf/frontend/primitives2d/path.py) and [path_elements.py](../../../src/cbpf/frontend/primitives2d/path_elements.py) | Declarative line/arc elements and required Close; normalizes coordinates and names into ContourIR. | Ordered connected segments, endpoint normalization, names and parameter expressions. |
| [SketchChain and OpenSketchChain](../../../src/cbpf/frontend/sketch.py) | Incremental line/tangent-arc construction tied to one active Sketch; finishes as OpenChainIR. | Ordered connected segments, endpoint validation, names and completed path identity. |

The target is shared path construction outside Sketch. A path is geometry, not an operation on a Sketch. Open/closed connectivity is a geometric property; it determines which consuming operations are valid. Both existing input forms can use a common normalizer instead of implementing coordinate and segment construction separately.

The closed and open IR representations currently differ: ContourIR carries named vertices, radii and position; OpenChainIR carries explicit points and permits tangent arcs with additional restrictions. Preserve both until a common representation can express their fields and validation without losing information. A path builder and a completed path value are different lifecycle roles; generalizing their owners does not mean merging mutable and immutable objects.

The proposed shared path owner can live with the existing planar path code. The exact reusable segment representation, the disposition of SketchChain/OpenSketchChain public names and the support for standalone open paths remain design questions. The existing public chain and closed Path2D behavior must not be changed by assumption.

### 4.3 Operations and references

| Current code | Proposed shared ownership |
| --- | --- |
| Sketch and Shape2D both normalize extrusion arguments | Existing operations/extrusion.py is the common entry for the supported closed planar inputs. The concrete receiver still supplies exact ownership and profile selection. |
| Sketch.revolve constructs RevolveIR; Sketch.sheet_metal and OpenSketchChain.contour_flange construct sheet rules | Operation-specific conversion belongs with the respective solid operations, using existing create_solid. |
| Sketch and Shape construct rectangular and linear patterns separately | Existing [pattern_inputs.py](../../../src/cbpf/frontend/pattern_inputs.py) and [pattern_quantities.py](../../../src/cbpf/ir/pattern_quantities.py) are already shared. Compare and consolidate duplicated public input conversion in one operation owner; keep domain-specific operands and return values. |
| SketchPattern stores owner/index and is also returned by mirror | It refers to an operation in an owner, rather than only a pattern. Compare with Feature (exact solid history snapshot) and OccurrencePattern (terminal occurrence producer) before introducing a shared operation-reference contract. |
| SketchProfileSelection stores owner and PatternProfileSelectionIR | Selection is an independent concern. Preserve the existing point and grid selection definitions in profile_selection.py; separate owner binding from selection-specific rules. |

```mermaid
flowchart LR
    Profile["Profile2D"] --> Planar["Shape2D contract"]
    Sketch["Sketch"] --> Planar
    Planar -->|completed source| Ops["Solid operation construction"]
    Ops -->|typed operation and participants| Creation["create_solid"]
    Creation --> Shape3D["Shape3D"]
    Sketch -->|local source| Local["Shared pattern input conversion"]
    Shape3D --> Local
    Local -->|domain-specific operation| Sketch
    Local -->|domain-specific operation| Shape3D
```

Do not promote SketchPattern to a universal result type merely because its name is too narrow. The three current kinds of handle refer to different entities: an owner-local address, a solid history snapshot and an occurrence result set. A common reference abstraction is justified only by a shared consumer and identical identity rules. The existing IR operand and operation-collection contracts are the starting point.

## 5. Impact and migration

| Current definition or consumer | Proposed change | Impact |
| --- | --- | --- |
| frontend/bodies/shape.py: Shape | Move concrete 3D class responsibility to Shape3D. | All 3D primitive subclasses, operation return types, material factories and runtime type guards. |
| frontend/primitives2d/shape.py: Shape2D | Separate the planar contract from concrete profile storage and registration. | Primitive subclasses, contour transformations, Boolean result creation and current direct imports. |
| frontend/sketch.py: Sketch | Derive from the common planar contract. | Its context lifecycle and local source identity must stay independent of primitive registration. |
| frontend/sketch.py: chain and pattern handles | Move genuinely reusable construction to the geometry/operation owner. | Existing public chain and selection names are still exported. Any retirement requires an explicit migration decision. |
| compilation/compiler.py | Use the common geometry contract for general root classification. | Keep Shape3D-specific Split, configuration and parameter-edit guards. General Shape must not make those checks apply to planar objects. |
| frontend/components/component.py | Recognize Shape3D as material root, not Shape. | Preserve component body restrictions, placement and local root identity. |
| frontend/operations/creation.py and bodies/shape.py:_commit_application | Construct Shape3D and keep the original atomic material transaction. | The current commit path uses Shape.__new__; class construction and return identities must be migrated together. |
| frontend facade and cbpf/__init__.py | Review concrete class exports and internal import paths. | Existing modeling syntax remains valid. Shape and Shape2D are not currently exported from cbpf's root; Sketch and its four related classes are. |

The prior review verified ten actual product imports of the root sketch module, including the compiler, Loft, component context, planar shapes/contours/text, body facade, tapered box and tube. Its removal also requires checking API source metadata, tests, examples, tooling and catalog models.

### 5.1 Verified product imports

All 28 candidate product modules listed for these three existing class paths in the static dependency inventory were inspected at the baseline revision. 27 contain at least one actual import; forge.py contains neither of its listed planar/sketch imports.

| Existing caller | Required type or service |
| --- | --- |
| frontend/operations/extrusion.py, creation.py | Shape3D result, existing material commit |
| frontend/operations/loft.py | Shape3D result; concrete completed Sketch sections |
| compilation/compiler.py | Common Shape for geometry-root recognition; Shape3D for solid-only configuration, parameter edits and Split checks |
| cbpf/__init__.py | Existing cut export, not the concrete Shape class |
| frontend/__init__.py | Sketch and its four existing public handle classes |
| frontend/components/component.py | Shape3D roots and build results; active sketch query |
| frontend/sketch.py | Shape3D result, concrete owned profile source rather than every Shape2D |
| frontend/primitives2d/__init__.py | Existing Shape2D export |
| frontend/primitives2d/shape.py | Shape3D result, sketch context, current concrete profile constructor and Boolean operands |
| frontend/primitives2d/contour.py | Concrete profile base; sketch context and diagnostic |
| frontend/primitives2d/circle.py, ellipse.py, rectangle.py, rounded_rectangle.py, regular_polygon.py, slot.py, text.py | Concrete profile base; text also queries active sketch |
| frontend/primitives3d/__init__.py | Existing Shape export |
| frontend/primitives3d/box.py, cone.py, cylinder.py, sphere.py, torus.py | Shape3D base |
| frontend/primitives3d/tapered_box.py, tube.py | Shape3D result, deferred Sketch construction |
| frontend/bodies/shape.py | Solid operands and allocation; deferred Sketch and completed-chain recognition |
| forge.py | No actual import; obsolete inventory permissions only |

### 5.2 Type-sensitive migration

| Existing expression | Required meaning after migration |
| --- | --- |
| compiler: isinstance(model, (Shape, Shape2D, Sketch, Component)) | General geometry Shape or Component. |
| compiler: isinstance(obj, (Shape, Component)) for final metadata | Shape3D or Component, not arbitrary geometry. |
| compiler: isinstance(model, Shape) and model.to_ir().geometry is a SplitIR | Shape3D only. |
| Component root validation, configuration collection and build result validation | Shape3D only for material geometry; keep the existing occurrence and placement types. |
| cut and Shape Boolean operators; material application consumed-root checks | Shape3D only. |
| Shape.__new__(Shape) in Split and atomic material commit | Allocate Shape3D, never the abstract Shape base. |
| Shape2D(Boolean2DIR(...)) | Construct the concrete planar expression implementation, not the abstract planar base. |
| Shape2D._boolean(other) | Check the admissible planar material-expression subtype. A Sketch must not become an implicit Boolean operand. |
| Sketch._pattern_source: isinstance(source, Shape2D) and source._owner is self | Check a concrete owned entity handle and its exact owner/index; a completed Sketch is not a local entity handle. |
| Loft and Shape path-pattern/fold/path-flange source guards | Retain their existing source domain and completed identity until the common path contract is established. |

A mechanical rename or a global replacement of Shape checks would therefore be incorrect. The compiler provides a concrete use for the common base; the material and planar-specific checks demonstrate where specialization is necessary. The verified product import inventory does not include tests, API metadata or external consumer source.

### 5.3 Migration order

1. Establish the common Shape and Shape2D contracts with the existing 3D and planar implementations. Demonstrate compiler root classification and exact 3D-only guards before changing unrelated operation owners.
2. Integrate Sketch as a planar specialization without primitive constructor side effects; preserve its context and completed IR.
3. Move shared path and operation input construction only after the open design decisions below identify their actual reuse. Retire the obsolete implementations rather than leave parallel paths.

### 5.4 Open design decisions

| Question | Required technical evidence |
| --- | --- |
| Existing Shape import compatibility | Complete source and consumer scan; determine whether the former bodies.shape.Shape name needs a temporary alias to Shape3D or can be migrated directly. |
| Shape2D implementation boundary | The product constructor and subtype guards are identified in Section 5.2. Check test and consumer imports and settle the concrete profile implementation name. |
| Common path representation | Map every existing segment and vertex field, names, rounding, tangent and parameter semantics; trace consumers for closed profile, fold line and contour flange. |
| Operation-reference reuse | Identify actual common consumers of owner-local references, named solid features and occurrence results. |
| Profile selection and pattern construction | Locate repeated conversion/identity logic and distinguish it from domain-specific selection and result rules. |
| Scope interface | Preserve token restoration and component ownership; check the current failure behavior if final registration raises. |
| Builder implementation boundary | Section 3.5 compares existing construction and proposes typed functions with stateful scopes where necessary. Specify the exact result allocation/commit boundary, sketch draft lifetime and migration of current-entity readers; trace additional operation families before deciding any shared base class. |

## 6. Architecture consistency

The [software architecture](../architecture/software-architecture.md) describes the current implementation.

| Section | Design impact |
| --- | --- |
| [2.4 Sketch ownership](../architecture/software-architecture.md#24-sketch-ownership-current-implementation) | The current standalone Sketch class diagram remains accurate for S185. Replace with the verified common Shape hierarchy when implemented. |
| [7.1 Cross-domain ownership comparison](../architecture/software-architecture.md#cross-domain-ownership-comparison) | Reuse existing IR operation/operand contracts; no competing operation graph. |
| [7.2 Frontend solid creation](../architecture/software-architecture.md#72-frontend-solid-creation-and-operation-ownership) | Keep existing shared extrusion and atomic material creation; adapt the concrete result to Shape3D. |
| [8. Source organization](../architecture/software-architecture.md#8-source-organization-improvement-program) | Source grouping follows shared geometry and operation ownership rather than a Sketch-only package. |

## 7. Acceptance and verification

| Technical criterion | Existing test reference and additional evidence |
| --- | --- |
| Common geometry classification preserves planar, sketch and solid roots; solid-only checks reject planar geometry. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`; [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`, `TEST-EXTRUDE-SKETCH`. New targeted hierarchy and compiler assertions required. |
| Sketch registration, entity indices, parameters and context restoration are unchanged. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`, `test_context_restored_on_error`; [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`. |
| Component scope and independent solid ownership are unchanged. | [test_component_authoring.py](../../../tests/unit/frontend/test_component_authoring.py): `test_component_direct_context`, `test_failed_scope_restores_root`, `test_invalid_component_context`. |
| Shared path construction preserves names, connectivity, closure, original parameters and completed path identity. | [test_path.py](../../../tests/unit/test_path.py): `test_equivalent_absolute_relative_and_polygon`, `test_symbolic_coincident_closure_preserves_exact_parameter_identity`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_open_chain_consumption_and_symbolic_identity`, `test_open_chain_must_finish_and_remain_open`. Add equivalence assertions for the shared path portion; explicit unfinished-chain root absence is not covered by the inspected case. |
| One authoritative IR definition per object; owned profile reads resolve the current entity, and completed handles and ModelIR preserve exact IR identity. | [test_profiles.py](../../../tests/unit/test_profiles.py): `test_independent_move_returns_new_value`, `test_boolean_is_not_contour_collection`; [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`. Add exact identity and no duplicate mutable slot checks, including active contour reads and registration failure. |
| Independent and owned profile transformations retain their semantics. | [test_contour_transformations.py](../../../tests/unit/frontend/test_contour_transformations.py): `TEST-CMIRROR-OWNED-COPY`, `TEST-CMIRROR-STANDALONE`, `TEST-CMIRROR-INVALID-OWNER`. |
| Pattern quantities and exact sources remain correct in each domain. | [test_pattern_quantities.py](../../../tests/unit/ir/test_pattern_quantities.py): `test_original_inclusive_count_is_shared`, `test_signed_pitch_is_shared`, `test_symbolic_quantities_preserve_units_and_identity`; [test_generic_pattern_source.py](../../../tests/unit/frontend/test_generic_pattern_source.py): `TEST-SOLPAT-GENERIC-SOURCE`; [test_sketch_pattern_validation.py](../../../tests/unit/frontend/test_sketch_pattern_validation.py): `TEST-SKPAT-INVALID-OWNER`; [test_occurrence_pattern.py](../../../tests/unit/frontend/test_occurrence_pattern.py): `TEST-OCCURRENCE-PATTERN-INTENT`. |
| Profile selection retains owner and exact grid index. | [test_profile_selection.py](../../../tests/unit/test_profile_selection.py): `TEST-PROFSEL-GRID-INTENT`, `TEST-PROFSEL-FOREIGN-GRID`; [test_profile_selection_validation.py](../../../tests/unit/frontend/test_profile_selection_validation.py): `TEST-PROFSEL-INVALID-GRID`. |
| Solid creation retains original operands, root consumption and history. | [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`; [test_revolve.py](../../../tests/unit/test_revolve.py): `TEST-REVOLVE-INTENT`; [test_loft.py](../../../tests/unit/test_loft.py): `TEST-LOFT-INTENT`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_sheet_base_replaces_sketch_root`, `test_fold_line_consumes_exact_sketch_and_sheet_roots`. |
| Common bases contain only shared contracts; retired paths and private scope imports are absent. | [test_architecture.py](../../../tests/static/test_architecture.py): `test_layer_dependencies`, `test_package_dependency_boundaries`; revise dependency inventory and add checks for the agreed source structure. |

Existing geometry regression references: [pattern and mirror](../../../tests/integration/forge/test_sketch_patterns_native.py), [sheet creation](../../../tests/integration/forge/test_sheet_metal_native.py), [Revolve](../../../tests/integration/forge/test_revolve_native.py), [Loft](../../../tests/integration/forge/test_loft_native.py). These are baseline test references, not results from an implementation of this Change.

The current proposal defines the geometry hierarchy and responsibility boundaries. The remaining questions in Section 5 prevent a final migration design for paths and references.
