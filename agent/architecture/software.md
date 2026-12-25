# Software architecture

This document describes the implemented CBPF product, its ownership boundaries,
execution flows and known limitations. For repository structure, build and
publication ownership see [Repository architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/architecture/orientation.md). The
[functional specifications](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/specifications) define required behavior.

## 1. System context

CBPF is a Python CAD modeling library. A model author describes geometry,
parameters, operations, components and references. CBPF constructs the
model intent and delegates geometry realization to a selected CAD backend.
It is not a geometric kernel. Model construction does not require an open
CAD session. The client decides when to execute, measure, save, export
or render a model.

```text
Python model / application
          |
          v
  CBPF frontend --> immutable ModelIR
                          |
                          v
                  Forge execution
                          |
                   Backend contract
                          |
               SolidCraft adapter
                          |
                  CAD runtime
```

The same public modeling interface and neutral IR can be consumed without
SolidCraft, for example to inspect intent. Support in a different CAD
backend requires its own verification. A scripted connector is a test
substitute for the communication boundary, not a second geometry engine.

## 2. Package boundaries

The following dependency view shows allowed directions between functional
owners, not a call sequence. An arrow means that the caller may depend
on the target's interface. It does not grant blanket permission for
every individual import.

```mermaid
flowchart TD
    Facade["Public facade: cbpf/__init__.py"] --> Frontend["Frontend: authored model and parameter expressions"]
    App["Application: Forge"] --> Compiler["Model compilation"]
    App --> Contract["Backend contract"]
    Compiler --> Frontend
    Compiler --> IR["Neutral IR"]
    Frontend --> IR
    Frontend --> Shared["Shared values and diagnostics"]
    IR --> Shared
    Contract --> IR
    Contract --> Shared
    Adapter["SolidCraft adapter"] --> Contract
    Adapter --> IR
    Adapter --> Shared
    Adapter --> Runtime["SolidCraft runtime protocol"]
```

The backend implementation supplies the contract; the application invokes
the configured implementation through that contract. Frontend and IR
never depend on a concrete backend. The root facade has no CAD math
implementation: it exports the frontend module itself.

| Owner | Actual source | Responsibility |
| --- | --- | --- |
| Public modeling | [frontend/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend) | Public objects, operation authoring, exact ownership and root registration |
| Common body facade | [frontend/shapes/shape3d.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/shapes/shape3d.py) | Authored body identity, composition, placement and operation entry points; primitive constructors depend on this common class |
| Construction | [frontend/construction/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/construction) | Typed primitive input conversion and temporary sketch builder; no separate model or root registry |
| Scalar authoring | [frontend/parameters/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/parameters) | Public symbolic expressions, declaration tracking, CAD math, compensation and conversion of authored edits |
| Neutral model | [ir/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir) | Immutable geometry and operation descriptions, parameters, references and component relations |
| Shared values | [shared/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/shared) | Geometry vocabulary, frames and diagnostics |
| Model loading | [compilation/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/compilation) | Execute trusted Python in scoped authoring, bind parameters and collect model roots |
| Application | [forge.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/forge.py) | Configure backend, own session lifecycle, load/execute and expose independent result operations |
| Backend contract | [backend/core/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/core) | Backend interface and results, neutral execution bookkeeping and assembly planning |
| SolidCraft adapter | [backend/solidcraft/](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft) | Plan typed CAD commands, realize model intent, resolve observed topology and validate results |

Frontend depends on IR and shared values, never on a backend client.
IR depends on shared values, not the frontend, execution engine or
transport. Forge coordinates through the backend contract and does not
dispatch on concrete geometry types. The adapter may read neutral IR and
use backend core, but must not import frontend internals. Shared values
do not know the adapter. The import and executor direction rules are
enforced by [static architecture tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/tests/static/test_architecture.py).
Development and documentation tooling are not required to model or
execute a CAD design.

The active package is `src/cbpf`, not the historical `forge/forge.py`.
Historical snapshots are independent source trees; they are not imported
by the active product.

### 2.1 Scalar authoring

```text
frontend/parameters/
  __init__.py       exports the existing scalar authoring interface
  expressions.py   Parameter, Expression, scalar conversion and tracking
  cadmath.py       seven symbolic math functions
  compensation.py  per-side manufacturing compensation
  edits.py         ordered set() intent, with final-root ownership check
```

`from cbpf import cadmath` exposes the actual frontend module; the
root package contains no separate cadmath.py. Component constructor and
instance parameter binding stays in
[components/parameters.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/components/parameters.py).
These responsibilities are not the same as neutral expression evaluation
or SolidCraft parameter commands.

```mermaid
flowchart LR
    API["Public Parameter / cadmath / grow / shrink"] --> Expr["expressions.py"]
    Math["cadmath.py"] --> Expr
    Comp["compensation.py"] --> Expr
    Edits["edits.py"] --> Expr
    Edits --> Scope["authoring: final-root check"]
    Expr --> Scalar["IR: ScalarIR / ParameterIR"]
    Edits --> EditIR["IR: ParameterEditIR"]
    Scalar --> Model["ModelIR validation"]
    EditIR --> Model
```

The public interface must reference the same class and function objects,
not parallel implementations or forwarding functions. The static
architecture inventory enforces actual file paths and allowed imports;
the export identity test in
[tests/unit/frontend/test_cadmath.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/tests/unit/frontend/test_cadmath.py)
checks the facade against the owning implementation.

### 2.2 Compilation flow

The five compilation modules now have a single owner: `compilation/`.
The parser selects source candidates; the preprocessor inserts binding calls;
the loader executes them in a scoped namespace; the compiler collects and
validates the final model. Signature binding distinguishes library factories
from ordinary model-author functions by their top-level package identity,
not the location of the binding module. Compilation depends only on the
frontend, neutral IR and shared values; it never imports Forge or a backend.

The file and memory loading routes share the same compiler. Both collect
the original completed IR objects in `ModelIR`; neither rebuilds the geometry
or replaces ordered occurrence actions. General geometry selection uses
`Shape`; final solid-only checks use `Shape3D`.
[Forge.load_file_model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/forge.py) reads source bytes,
then delegates to load_model. Model compilation executes trusted Python;
it is not a security sandbox and does not start a CAD session.

```mermaid
flowchart TD
    File["Python file"] --> Read["Forge.load_file_model: read bytes"]
    Read --> Load["Forge.load_model: scoped imports"]
    Memory["Source text or bytes"] --> Load
    Load --> Compile["compiler.py: collect_roots context"]
    Compile --> Parse["loader.py / parser.py: parse and find root calls"]
    Parse --> Preprocess["preprocessor.py: insert parameter bindings"]
    Preprocess --> Exec["Execute trusted Python with declaration and num tracking"]
    Exec --> Verify{"Declarations and final-root rules valid?"}
    Verify -->|No| Error["ForgeError: model load or definition"]
    Verify -->|Yes| Root{"Explicit model?"}
    Root -->|No| Implicit["Collect surviving roots; reject missing model"]
    Root -->|Yes| Explicit["Validate selected root or assembly members"]
    Implicit --> Validate["Construct ModelIR: owners, parameters, configurations, edits, drawings"]
    Explicit --> Validate
    Validate -->|Invalid| Error
    Validate -->|Valid| Intent["Return neutral ModelIR"]
```

Source owners:
[model_loader](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/compilation/loader.py),
[model_compiler](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/compilation/compiler.py),
[model_preprocessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/compilation/preprocessor.py),
[root_parameter_binding](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/compilation/root_parameter_binding.py)
and [ModelIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/model.py).
The parameter and ownership tracking contexts are scoped to model authoring.
The return value retains declared dependencies, not runtime body handles.

### 2.3 Body ownership

The Shape3D class lives under `frontend/shapes/`, not
`primitives3d/`. Primitive constructors, sketch extrusion, loft and
components use the same body type. Shape3D depends on the existing
Operand/Application protocol, ownership registration and neutral intent;
it does not initialize concrete primitive packages. The placed Hole and
plastic types appear in annotations only. Existing primitive package
exports refer directly to the same Shape3D class.

```mermaid
flowchart LR
    Primitive["Primitive constructors"] --> Construction["construction/primitives3d.py: typed IR"]
    Primitive --> Body["shapes/shape3d.py: Shape3D"]
    Construction --> IR
    Sketch["Sketch / loft"] --> Body
    Components["Component authoring"] --> Body
    Body --> Operand["Operand / Application"]
    Body --> Ownership["Authoring registration"]
    Body --> IR["Neutral Shape3DIR"]
```

Typed construction functions convert dimensions and return IR without
registering a model object. The public primitive keeps its original class.
The shared application commit in Shape3D registers primitives, single-result
operations and any intermediate authored identities atomically. Exclusive
operations add their existing current-root and metadata preflight. Selecting a
Split role activates both sibling roots in an enclosing atomic scope.
A failed authoring commit restores root/owner registration and feature
capture. This is a Python authoring guarantee, not a CAD transaction.
Further extraction must preserve these boundaries and exact source
identity; moving a class alone does not resolve responsibility debt.

The common frontend Shape class only declares to_ir(). It has no geometry fields or registration behavior. Shape2D and Shape3D implement it. Sketch and Component remain separate classes. The compiler recognizes both geometry dimensions through Shape while solid-only operations continue to require Shape3D.

```mermaid
classDiagram
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Shape2D --> "0..1" Sketch : owner and index
```

### 2.4 Sketch ownership (current implementation)

[Sketch](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/sketches/sketch.py) collects planar geometry and
sketch-level operations in one local coordinate system. Its
[SketchBuilder](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/construction/sketch.py) owns the
temporary workplane, entity expressions, pattern list and unfinished chain.
The builder also owns the single active context. A completed sketch supplies
a profile or guide to a solid operation; it no longer retains its builder.

```mermaid
classDiagram
direction TB
class Sketch {
    +chain()
    +extrude()
    +revolve()
    +to_ir()
}
class SketchBuilder {
    +append_entity()
    +resolve_entity()
    +append_operation()
    +finish()
}
class Shape2D {
    +move()
    +extrude()
    +to_ir()
}
class SketchIR
class PathBuilder
class Path2D
class PathIR
class OperationReference
class ProfileSelection
class Shape2DIR
class SketchOperationIR
Sketch --> "0..1" SketchBuilder : during construction
Sketch --> "0..1" SketchIR : completed value
SketchBuilder --> "0..*" Shape2DIR : current expressions
SketchBuilder --> "0..*" SketchOperationIR : ordered patterns
SketchBuilder --> "0..1" PathBuilder : temporary open path
PathBuilder --> Sketch : exact owner
PathBuilder ..> Path2D : finish creates owner/index handle
Shape2D <|-- Path2D
Shape2DIR <|-- PathIR
Path2D ..> PathIR : resolves through owner or own IR
Shape2D --> "0..1" Sketch : owner and index
OperationReference --> Sketch : owner and operation index
OperationReference ..> ProfileSelection : select or exclude
ProfileSelection --> Sketch : exact owner
SketchIR --> "0..*" Shape2DIR : immutable expressions
SketchIR --> "0..*" SketchOperationIR : immutable patterns
```

[Shape2D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/shapes/shape2d.py) holds its own IR
outside a sketch. Inside a sketch it holds the owner and local index only.
Move and in-place mirror update that index with an operation that retains
its original source; an independent copy receives a new index. Named
contour reads resolve the current expression during construction or in the
completed IR. Operation references use a separate operation index; profile selection
keeps the exact sketch owner and typed selection intent. The frontend and IR
use the same selectable-grid rule. Sketch methods delegate pattern construction
to `frontend/operations/pattern.py`. Solid body and applied pattern methods
use the same module, retaining their own result and source semantics. It reuses the existing rectangular
input conversion and neutral pattern quantities.

```mermaid
flowchart TD
    E["Enter Sketch"] --> B["Activate builder"]
    B --> A["Append entity or sketch operation"]
    A --> F["Finish immutable SketchIR"]
    F --> R["Register root in owner transaction"]
    R --> S["Release builder and restore scope"]
    B -. "Exception / incomplete chain" .-> X["No completed IR or root"]
    F -. "Validation failure" .-> X
    R -. "Registration failure: rollback" .-> X
    X --> S
```

[PathBuilder](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/construction/path.py) converts
declarative and incremental path inputs to one PathIR. An unfinished open
path is temporary builder state; finishing transfers the original path to
SketchBuilder's entity list. Path2D holds the exact owner and index, not a
second path definition. The other frontend objects query the active scope
through the construction module's accessor. `OperationReference` retains an
exact sketch owner and local operation index. `ProfileSelection` retains the
same owner and typed selection intent. The compiler and solid operations
consume the completed `SketchIR`, not the builder. The SolidCraft sketch
translator iterates `SketchIR.operations` in authored order; the executor
uses the same collection and the derived open-path role.

## 3. Model intent, identity and history

A Shape3D is an authored value, not a SolidCraft body handle. An operation
returns a new Shape3D and retains its exact preceding Shape3DIR and any
operands. Authoring registration identifies the owning component and
the surviving roots. The existing operand contract prepares applications
before committing authoring state; unrelated or invalid operands must
not partly update the roots. A Hole or plastic operation can represent
placement intent without becoming an independent solid.

### 3.0 Shape and Operation domain model (S185)

The current model builds on accepted Change 0454 at DEV 65c25d96,
permanent qualification 50474387794 and immutable snapshot 3177c3db.
Change 0455 A02 separates the geometry hierarchy from the operation
hierarchy and clarifies the common and solid-specific contracts. The [completion review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/history/reviews/step0185-semantic-revolved-edges.md)
records the reviewed scope and retained limitations. The prior [S185 object-model review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/notes/planning/s185-object-model-review.md)
records the defect and earlier architecture evidence. The actual
source owners are [history.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/operations/history.py),
[origin.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/operations/origin.py),
[ShapeIR and Shape2DIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/geometry.py),
[Shape3DIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/shape.py), and
[frontend Shape3D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/shapes/shape3d.py).

```mermaid
classDiagram
direction TB
class Shape3D {
    _intent : Shape3DIR
    fillet()
    chamfer()
    circular_pattern()
}
class ShapeIR {
    <<abstract>>
    operations : OperationCollection
    to_dict()
}
class Shape2DIR {
    <<abstract>>
    entity_geometry()
    is_profile_expression()
}
class Shape3DIR {
    geometry
    position
    producer : Shape3DOperationIR
    operations : ShapeOperationCollection
}
class OperationIR {
    <<abstract>>
    operands() OperandCollection
}
class Shape3DOperationIR {
    to_dict()
    lineage()
    operands() OperandCollection
    auxiliary_operands()
    material_dependencies()
    origin_coordinates()
    has_associative_datum()
    associative_datum(owner,normal)
    scale_pivot_relative(anchor,pivot)
    material_restriction()
    allows_feature_name()
    operation_name_receiver()
    allows_feature_pattern()
    allows_join_operand_reference()
    provides_named_feature_faces()
}
class PrimitiveGeometryIR {
    half_extents()
    local_cardinal_half_extents()
    orientation_frame()
    reoriented(frame)
    anchor_offset(anchor)
}
class SourceOperationIR {
    source : Shape3DIR
    lineage()
    origin_coordinates()
}
class ExtrudeIR
class RevolveIR
class LoftIR
class SheetBaseIR
class BooleanIR
class EdgeModifierIR
class HoleIR
class BodyPatternIR
class JointCutIR
class SplitIR
class SplitSideIR
class OperationCollection {
    <<abstract>>
    ordered()
    index_of(operation)
    __iter__()
    __len__()
    __getitem__()
}
class ShapeOperationCollection {
    result : Shape3DIR
    snapshots()
    ordered()
    offsets(targets)
    resolve_refs(refs)
    source_path()
    restricted_origin()
    named_operations()
    join_operands()
}
class OperandCollection {
    items : tuple
    by_role()
}
class OperandReference {
    role : str
    value : object
}
class Lineage {
    receiver
    tools
    relation
    continuity
    use : MaterialUse
    source_continuity
}
class RestrictedMaterial {
    <<enumeration>>
    SCALED
    RETAINED_SPLIT
    COMPLETE_SPLIT
    JOINT
    accepts(use)
}

ShapeIR <|-- Shape2DIR
ShapeIR <|-- Shape3DIR
Shape3D --> "1" Shape3DIR : immutable intent
Shape3DIR --> "1" Shape3DOperationIR : resolved producer
Shape3DIR --> "0..1" SplitSideIR : selected output role
Shape3DIR ..> ShapeOperationCollection : derived view
OperationCollection <|-- ShapeOperationCollection
ShapeOperationCollection --> "1" Shape3DIR : result
OperationCollection ..> OperationIR : exact original instances
OperationIR <|-- Shape3DOperationIR
OperationIR ..> OperandCollection : derived view
OperandCollection *-- "0..*" OperandReference
Shape3DOperationIR ..> Lineage : returns when applied
Shape3DOperationIR ..> RestrictedMaterial : declares restriction
Lineage --> "1" Shape3DIR : receiver
Lineage --> "0..*" Shape3DIR : tools
Shape3DOperationIR <|-- PrimitiveGeometryIR
Shape3DOperationIR <|-- ExtrudeIR
Shape3DOperationIR <|-- RevolveIR
Shape3DOperationIR <|-- LoftIR
Shape3DOperationIR <|-- SheetBaseIR
Shape3DOperationIR <|-- JointCutIR
Shape3DOperationIR <|-- SplitIR
Shape3DOperationIR <|-- SourceOperationIR
Shape3DOperationIR <|-- BooleanIR
SourceOperationIR <|-- EdgeModifierIR
SourceOperationIR <|-- HoleIR
SourceOperationIR <|-- BodyPatternIR
SourceOperationIR --> "1" Shape3DIR : source
SplitSideIR --> "1" Shape3DIR : exact split producer
```

The class diagram is deliberately not a family of public wrappers.
An ordinary primitive and a composite solid both use Shape3DIR. A
composite result is distinguished by its operation and operands, not
a parallel CompositeShape implementation. SplitSideIR describes a
selected output role, not another producing operation. Its producer
property refers to the same SplitIR as its sibling role. Whole-body
patterns and joint cuts are material sets, not implicit Boolean joins.
Component and occurrence ownership remains distinct.

| Class / relationship | Invariant |
| --- | --- |
| ShapeIR | Common geometry interface for inspection and operation history. Shape2DIR and Shape3DIR derive their ordered operations from the original expressions or receiver snapshots. SketchIR remains separate. |
| OperationIR | Common abstract operand contract for explicit operations, independent of geometry dimensions and CAD backends. |
| Origin resolution | Shape3DOperationIR provides an optional operand-derived origin. If absent, Shape3DIR uses its own position. SourceOperationIR follows its source by default; BooleanIR, ScaleIR and PrimitivePlacementIR retain their own origin calculation. |
| Shape3DIR.geometry | Shape3DOperationIR or an explicit SplitSideIR output role. Construction, inspection, default center placement and ordered relative Move no longer enumerate concrete solid operations. Analytic primitive and attachment datum behavior remains specialized. |
| Shape3DIR.producer | Original operation object; resolves a selected partition role to its actual producer. No new operation is allocated on lookup. |
| Shape3DOperationIR | Abstract inspection contract for actual solid producers. Creation defaults to no receiver; applied operations expose existing Lineage. Concrete fields and validation remain in their owners. Both producers and output roles expose lineage directly. |
| OperandCollection | Ordered, immutable tuple of references to original typed objects. Material receiver, tools, support, profile sections, guides, axes, selection and earlier operation roles are distinct. Not a second dependency graph. |
| OperationCollection | Shared read-only ordered view of original operation objects and exact identity lookup. |
| ShapeOperationCollection | Solid receiver history. One cycle-safe _walk owns traversal; ordered() returns operations oldest first and snapshots() returns Shape3DIR results newest first. |
| Receiver history view | `receiver_history` delegates to snapshots(include_creation=False) for existing material-application queries; it contains no separate history traversal or selector. |
| Primitive placement | Shape3DIR and the SolidCraft translator use PrimitivePlacementIR for common geometry, copy dependency collection and numeric placement. Attachment retains its exact observed-support route. |
| Adapter source history | Shell-relative face resolution, moved cylinder tool selection and stable Scale/Split source validation consume the same original snapshots. The SolidCraft adapter retains its separate eligibility and observed topology rules; Scale and Split share unannotated source validation. |
| Operation names | The producer supplies the exact eligible receiver, or none. Shape3DIR validates spelling and receiver-history uniqueness; feature-name policy stays separate. Only the existing edge modifier family supplies a receiver for operation names. |
| Restricted material ownership | One identity closure and exclusivity validator in component material ownership; Split restrictions share the same membership set. Exact selected roles remain separately accounted for. |
| Observed body effects | BodyResponse validates changed-only effects in the returned CAD inventory. Command-specific eligibility and exact BodyExecution result keys remain independent. |
| Planned material continuation | ShapeTranslator keeps one exact-key restriction map and applies RestrictedMaterial.accepts. Stable scalar source and owner scope are shared; selected roles and command-specific constraints remain explicit. |
| Command result and primitive lowering | Command declares result role and material demand; PlannedCommand retains fixed participation and independent text metadata. PrimitiveCommand owns creation/Boolean serialization, and BodyCommand shares optional receiver binding. Geometry fields remain on concrete commands; observed effect validation is independent. |
| Source-result lifetime | CopyBodyCommand and MirrorCommand declare preservation of the original logical target result. The same declaration determines planned availability and observed independent creation/consumption; ordinary receiver operations advance the logical key. Exact name, ownership and dependent removal checks remain separate. |
| Planned receiver history | One ordered scalar target traversal supplies exact authored source paths and applied feature spans. Tools, fixed participants and role-valued targets are not flattened into that path. Cyclic histories cannot be accepted as complete spans. |
| Datum and positioning admission | Shape3DIR uses the declared material restriction for datum availability and the shared operation collection for the primitive source of a Move. Ordinary and retained Move share lowering; the latter still requires owner-local positioning. |
| Observed sketch relationships | The SolidCraft relationship binder validates original and projected curve inventories once for anchors, dimensions and geometric constraints. The executor retains authored command order and independent solved identity/value checks. |
| Restricted result metadata | Shape3DIR uses the existing RestrictedMaterial and exact lineage receiver to validate result metadata once. A scaled result preserves its receiver's name; complete and retained partition results remain unnamed. Both reject additional feature/material/appearance and local displacement metadata. |
| Reference admission | Face and Reference use one Shape3DIR check against the existing restricted material history. Analytic datum calculations and observed face binding retain their separate responsibilities. |
| Relative Move | Move2DIR and Move3DIR share MoveIR, the original source and displacement contract. Ordinary analytic primitives, retained and composite results, and ordinary Attach/Align placements use the same ordered Move3DIR construction. The original constructor and relative placement are retained; literal_placement_source calculates their position for references and eligible initial CAD commands. Selected-side activation and exact owner accounting remain separate from construction. A named creation feature retains its original result; later moves preserve the feature binding and use ordered SolidCraft commands. Material and appearance on an initial placement remain on their exact authored results. The SolidCraft plan resolves the latest value of each category through the literal translation chain and assigns it to the final result or earlier independent copy source. |
| Absolute position | Position3DIR retains the original shape, absolute target and selected anchor. It shares Translation3DIR with Move3DIR; the relative displacement is calculated from the original datum, not stored as an additional authored move. Exact zero displacement retains the current shape. The same material and appearance ownership rule applies to literal absolute placement. |
| Reusable construction plane | ConstructionPlaneIR retains the original ordered owner-axis move and rotation groups. Its origin is calculated from the move tuples; no second origin field is stored. The SolidCraft plane cache reuses the calculated frame within the same owner without changing the authored reference history. |
| Applied Pattern and Mirror sources | Both use the same exact receiver offsets and `ShapeOperationCollection.resolve_refs()`. Encoding and decoding walk the original receiver only once per selection. One or more original operations are stored as `operation_refs`; a named Feature handle resolves the same original operation as its applied operand. Backend eligibility is separate from identity. |
| Source continuity | RETAIN follows an authored source on the continuing receiver; DEFINITION permits definition discovery only when requested; STOP ends source lookup. None asserts evaluated edge survival. |
| Application | Existing Operand/Application prepares exact ordered receiver snapshots. Validation uses lineage receiver identity and SAME continuity, then commits through existing atomic registration. |

### Operation families and application contract

**Shape3DIR — solid producers and transformations.** The overview above shows the shared structure. The following two class
diagrams enumerate the currently implemented solid producers. They
are separated to keep the diagrams readable; both use the same
Shape3DOperationIR base. PrimitiveGeometryIR is the sole analytic primitive contract. Shape3DIR consumes it rather
than enumerating concrete types. The primitives own their attachment
orientation behavior; SolidCraft retains explicit translator
registration and rejects unregistered geometry.

```mermaid
classDiagram
direction LR
Shape3DOperationIR <|-- PrimitiveGeometryIR
PrimitiveGeometryIR <|-- CentrallySymmetricPrimitiveIR
CentrallySymmetricPrimitiveIR <|-- BoxIR
CentrallySymmetricPrimitiveIR <|-- CylinderIR
PrimitiveGeometryIR <|-- ConeIR
CentrallySymmetricPrimitiveIR <|-- SphereIR
CentrallySymmetricPrimitiveIR <|-- TorusIR
Shape3DOperationIR <|-- ExtrudeIR
Shape3DOperationIR <|-- RevolveIR
Shape3DOperationIR <|-- LoftIR
Shape3DOperationIR <|-- SheetBaseIR
Shape3DOperationIR <|-- SheetContourFlangeIR
Shape3DOperationIR <|-- JointCutIR
Shape3DOperationIR <|-- SplitIR
Shape3DOperationIR <|-- PrimitivePlacementIR
PrimitivePlacementIR <|-- AttachmentIR
PrimitivePlacementIR <|-- AlignmentIR
ExtrudeIR --> "1" SketchIR : sketch or profile
RevolveIR --> "1" SketchIR : section
LoftIR --> "2" SketchIR : ordered sections
SheetBaseIR --> "1" SheetRuleIR : rule
SheetBaseIR --> "1" SketchIR : blank
SheetContourFlangeIR --> "1" SketchIR : guide
SheetContourFlangeIR --> "1" SheetRuleIR : rule
JointCutIR --> "2..*" Shape3DIR : targets
JointCutIR --> "1" Shape3DIR : tool
SplitIR --> "1" Shape3DIR : stock
```

ExtrudeIR accepts either one SketchIR or one planar Shape2DIR; the
diagram shows its sketch alternative. Loft currently accepts exactly
two ordered sections; their identity and order remain explicit.
The typed operands are existing objects, not generic parameter
dictionaries. Scalar dimensions, options and their unit metadata
remain fields of the actual operation.

```mermaid
classDiagram
direction LR
Shape3DOperationIR <|-- BooleanIR
Shape3DOperationIR <|-- ScaleIR
Shape3DOperationIR <|-- SourceOperationIR
SourceOperationIR <|-- DatumPreservingOperationIR
OperationIR <|-- MoveIR
MoveIR <|-- Move3DIR
DatumPreservingOperationIR <|-- Translation3DIR
Translation3DIR <|-- Move3DIR
Translation3DIR <|-- Position3DIR
DatumPreservingOperationIR <|-- BodyRotateIR
DatumPreservingOperationIR <|-- BodyRenameIR
SourceOperationIR <|-- BodyCopyIR
SourceOperationIR <|-- BodyMirrorIR
SourceOperationIR <|-- FeatureMirrorIR
SourceOperationIR <|-- BodyPatternIR
SourceOperationIR <|-- EdgeModifierIR
SourceOperationIR <|-- ShellIR
SourceOperationIR <|-- DraftIR
SourceOperationIR <|-- HoleIR
SourceOperationIR <|-- PlasticIR
SourceOperationIR <|-- SheetFoldIR
SourceOperationIR <|-- SheetEdgeFlangeIR
SourceOperationIR <|-- SheetHemIR
SourceOperationIR <|-- SheetPathFlangeIR
SourceOperationIR <|-- SheetPerforateIR
BooleanIR --> "1" Shape3DIR : left receiver
BooleanIR --> "1" Shape3DIR : right tool
SourceOperationIR --> "1" Shape3DIR : source
ScaleIR --> "1" Shape3DIR : source
```

The existing frontend Operand protocol and Application are the
transaction boundary, not a second operation hierarchy.

```mermaid
classDiagram
class Operand {
    <<interface>>
    _accepts_relation(relation)
    _apply_to(receiver, relation) Application
    _source_key()
}
class Application {
    steps : tuple
    consumed : tuple
}
class Shape3D
class PlacedHole
class PlacedPlasticFeature
class Shape3DIR
class Shape3DOperationIR
Operand <|.. Shape3D
Operand <|.. PlacedHole
Operand <|.. PlacedPlasticFeature
Operand ..> Application : prepares
Application --> "1..*" Shape3DIR : exact prepared steps
Shape3DIR --> "1" Shape3DOperationIR : resolved producer
```

Application's consumed objects are original authoring roots, typed
as objects because not every consumed root has the same frontend
class. The existing authoring owner validates them before registration.
Each prepared step must retain the exact preceding receiver and SAME
continuity. A failed preparation must not partly consume roots or
capture a named feature. The owner-local Shape3D/Component boundary
and material-result roles remain separate from this protocol.

### Concrete object instance

```mermaid
flowchart TB
    R3["final : Shape3DIR"] --> C["chamfer : EdgeModifierIR"]
    C -->|receiver| R2["repeated : Shape3DIR"]
    R2 --> P["repeat : BodyPatternIR"]
    P -->|receiver| R1["drilled : Shape3DIR"]
    P -. selected operation .-> H["drill : HoleIR"]
    R1 --> H
    H -->|receiver| R0["blank : Shape3DIR"]
    R0 --> E["extrude or revolve : Shape3DOperationIR"]
    E -->|profile| S["section : SketchIR"]
    R3 -. derived .-> O["operations : OperationCollection"]
    O -. original instances .-> E
    O -. original instances .-> H
    O -. original instances .-> P
    O -. original instances .-> C
```

The collection never modifies an earlier snapshot. An independently
created cutting tool belongs to the material dependency graph, not the
receiver's private applied history. An independent copy starts a new
receiver history; its original definition can still be found when
definition discovery is explicitly requested. Material results and
observed CAD identities are kept separate from these authored objects.

### Named-source resolution and execution

```mermaid
sequenceDiagram
    participant F as Shape3D / frontend
    participant C as OperationCollection
    participant O as Shape3DOperationIR
    participant P as PlanContext
    participant T as TopologyExecutor
    F->>C: source_path(profile, definition discovery)
    C->>O: lineage and operands by role
    O-->>C: exact original source
    C-->>F: authored contour owner
    Note over F: validate exact reference and normalize selector
    P->>C: source_path(profile, evaluated receiver scope)
    C-->>P: exact authored origin and receiver path
    P->>P: authored_source_path via planned target identity
    P->>T: demanded source boundary and actual command index
    T->>T: observe exact geometry and adjacency
    T->>T: rebind surviving exact edge on current result
```

The candidate removes independent frontend and named-edge material
origin traversals. The planner records the exact authored result in
PlannedCommand (inspection-only metadata, not a serialized command or
another global cache). It maps the already resolved source to the
actual target ancestry instead of recognizing concrete Extrude or
Revolve command families. Only qualified rigid transforms are applied
to the observed source geometry. The adapter still owns geometric
mapping, selection eligibility and command realization. A named pick
contains one exact contour element. The concrete pick maps that
element into an expected physical edge; it does not store a mixture
of optional extrusion and revolution parameters.

```mermaid
classDiagram
class ContourBoundary {
    vertex(name, curve, previous)
    profile(name, sides)
    supports_profile_faces
}
class LinearBoundary {
    lower : float
    upper : float
}
class CircularBoundary {
    axis_origin : XYZ
    axis_direction : XYZ
}
class NamedPick {
    name : str
    kind : str
    curve : str
    previous : str
    observe(frame, curve, local)
}
class LinearVertexPick {
    lower : float
    upper : float
}
class CircularVertexPick {
    axis_origin : XYZ
    axis_direction : XYZ
}
class ProfilePick {
    extent : float
}
class ObservedPick {
    start : XYZ
    end : XYZ
    center
    radius
    edge_name
    adjacency
}
ContourBoundary <|-- LinearBoundary
ContourBoundary <|-- CircularBoundary
NamedPick <|-- LinearVertexPick
NamedPick <|-- CircularVertexPick
NamedPick <|-- ProfilePick
LinearBoundary ..> LinearVertexPick : creates
LinearBoundary ..> ProfilePick : creates
CircularBoundary ..> CircularVertexPick : creates
NamedPick ..> ObservedPick : maps
```

The common observer resolves the exact source curve and shared vertex
once, calls the pick's mapping, and validates the resulting edge and
adjacent faces. Linear and circular mappings retain only the data
their geometry requires. A full revolve has no extrusion caps, so
CircularBoundary does not support profile-face selection. Sheet
skins reuse ProfilePick. Loft's multiple source roles are represented
neutrally but its evaluated named boundaries are not implemented.
The single-sketch observation path remains bounded. Scale, feature
mirror and other unmeasured topology mappings remain explicitly
unsupported. Named sheet selection and named operation binding now
use the same exact authored origin mapping. SheetBaseIR remains the qualified
physical skin producer; an applied named operation must still have a
qualified observed feature lowering. Neither consumer reconstructs
its source from command-family recognition. This does not imply full
generic topology closure.

This is authored dependency, not a list of realized SolidCraft
features. These identities must remain distinct:

| Identity | Owner | Meaning |
| --- | --- | --- |
| Authored operand | Frontend and IR | The exact object used in the model, not an equal geometry value |
| Applied operation | IR | The result snapshot that records an application to its exact receiver |
| Material receiver | IR / execution | The continuing material relationship, independent from a particular transient handle |
| Material output role | IR / execution | A selected output of an exact producer, distinct from its complete material set |
| Plan index and feature span | Adapter planner | The ordered command indices that realize a demanded applied operation |
| Observed body and feature | Adapter execution | Identities returned by the CAD runtime and validated in the owning scope |
| Geometric reference | IR / adapter topology | Authored reference intent resolved to actual current geometry when necessary |

[Lineage and operation collections](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/operations/history.py)
are the neutral relationship model. Material dependencies include
receiver and tools. Receiver history traverses only the receiver and
stops at explicit continuity boundaries such as an independent copy or
whole-body repetition. It does not search the private history of a tool
or another component. The history is not proof that a face or edge still
exists.

The neutral [material ownership analysis](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/component.py)
validates exact authored material paths and disjoint role accounting in
their local owners. The adapter reuses its transient path counts, node
identities and shared producer identities. It independently checks
additional incoming references (including non-material datum references)
and backend-specific operation eligibility. The analysis is not a
persistent registry, a CAD handle map or a proof of saved geometry.
Owner inspection binds role producer declarations by first authored use,
without serializing the same Move source subtree at every level.

Exact operation matching is independent of the requesting use.
Pattern and Mirror selection use the same exact receiver-history offsets.
Pattern stores a single ordered collection for one or more sources; a
completed named Feature and its applied operand resolve identically.
Exact fillet/chamfer results are eligible in neutral pattern intent;
other MODIFIER relations are not admitted. The same policy
governs source selection and offset encoding/decoding. Naming for
configuration, cut suppression and geometric references retain their own
rules. SolidCraft supports the separately specified immediate modifier
repeat and bounded grouped spans; neutral selection is broader than
those qualified cases. See the [solid patterns specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/specifications/features/solid-patterns.yml).

### Primitive relative placement

```mermaid
classDiagram
Shape3DOperationIR <|-- PrimitivePlacementIR
PrimitivePlacementIR <|-- AttachmentIR
PrimitivePlacementIR <|-- AlignmentIR
PrimitivePlacementIR --> "2" Reference : exact participants
Shape3DIR --> PrimitivePlacementIR : authored frame
Reference ..> PrimitivePlacementIR : original child geometry
class PrimitivePlacementIR {
    center_frame()
    orientation_frame()
    origin_position()
    effective_geometry()
    lineage()
    auxiliary_operands()
}
```

Attachment and alignment share their original participants, placement
boundary lineage and authored frame contract. Their distinct mating
and parallel displacement calculations remain in the concrete
operations. Shape3DIR and Reference no longer enumerate the two
concrete relative-placement types. Reference resolves local cardinal
supports using the original child geometry rather than the
world-oriented effective primitive. SolidCraft retains explicit
mappings and its observed-support restriction.

### Authored associative datum resolution

A body reference delegates authored support resolution to the operation
that produced its exact Shape3DIR snapshot. The operation declares
whether it initiates the associative path and separately resolves
qualified support. Box contributes its analytic support when joining
another eligible producer, but does not initiate the path by itself.
The public Reference.extrusion_datum name and existing restrictions
remain unchanged. Observed native face and edge selection are separate
adapter responsibilities.

```mermaid
classDiagram
direction TB
class Reference {
    owner : Shape3DIR
    is_extrusion_datum
    extrusion_datum()
}
class Shape3DIR {
    geometry
    position
    has_associative_datum()
    associative_datum(normal)
    primitive_cardinal_datum(normal)
}
class Shape3DOperationIR {
    has_associative_datum()
    associative_datum(owner,normal)
    scale_pivot_relative(anchor,pivot)
}
class DatumPreservingOperationIR {
    source : Shape3DIR
    transform_datum(point,basis)
}
Reference --> "1" Shape3DIR : exact owner
Shape3DIR --> "1" Shape3DOperationIR : delegates support
Shape3DOperationIR <|-- ExtrudeIR
Shape3DOperationIR <|-- LoftIR
Shape3DOperationIR <|-- BooleanIR
Shape3DOperationIR <|-- PrimitiveGeometryIR
PrimitiveGeometryIR <|-- CentrallySymmetricPrimitiveIR
CentrallySymmetricPrimitiveIR <|-- BoxIR
Shape3DOperationIR <|-- SourceOperationIR
SourceOperationIR <|-- DatumPreservingOperationIR
OperationIR <|-- MoveIR
MoveIR <|-- Move3DIR
DatumPreservingOperationIR <|-- Translation3DIR
Translation3DIR <|-- Move3DIR
Translation3DIR <|-- Position3DIR
DatumPreservingOperationIR <|-- BodyRenameIR
DatumPreservingOperationIR <|-- BodyRotateIR
DatumPreservingOperationIR --> "1" Shape3DIR : source
BooleanIR --> "2" Shape3DIR : join participants
ExtrudeIR --> "0..1" SketchIR : source
class SketchIR {
    associative_frame()
}
```

DatumPreservingOperationIR preserves the original associative datum.
Move changes the point symbolically; Rename preserves point and basis;
Rotate uses the original source's origin as the pivot. The shared
implementation adds its owning shape's position once. BooleanIR computes the outermost support along matching normals.
ExtrudeIR owns finite extent and profile support, LoftIR owns section
support, and SketchIR resolves its existing allowed source plane.
The generic Shape3DIR and Reference no longer classify these seven
concrete operation families for associative datum resolution.

### 3.1 Applied-source selection

The frontend selection path in
[Shape3D._pattern_source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/shapes/shape3d.py)
and the neutral history owner are separate from backend realization.

```mermaid
flowchart TD
    Start["Pattern or applied Mirror request"] --> Source{"Source selection"}
    Source -->|No sources| Whole["Whole-body operation"]
    Source -->|Applied operands or results| Owner["Validate owner and exact applications"]
    Source -->|Completed Feature| Named["Resolve exact original operation"]
    Owner --> Encode["ShapeOperationCollection.offsets: encode exact sources"]
    Named --> Encode
    Encode --> IR["BodyPatternIR or FeatureMirrorIR"]
    IR --> Decode["ShapeOperationCollection.resolve_refs: exact ordered snapshots"]
    Whole --> WholePlan["Whole-body command planning"]
    Decode --> Backend{"Qualified adapter lowering for selected source?"}
    Backend -->|No| Unsupported["Backend translation diagnostic"]
    Backend -->|Yes| Plan["Typed plan with demanded feature span"]
```

The distinct material-only default used by suppression is not replaced
by pattern eligibility. Immediate modifier repeats, cut/revolve replay
and bounded grouped spans have their own measured backend requirements.
A named composite cut retains its Combine command; an unnamed composed
cut may use an ordered multi-command span. These depend on the selected
operation and planned span, not the public handle used to select it.

## 4. Geometry and references

A primitive, sketch, extrusion, revolution or loft describes authored
geometry. A datum or anchor describes a frame and position; it must not
be silently substituted for an actual material face. Parameters and
derived scalar expressions retain their declaration identity and units.
Field-owned unit roles and the shared parameter traversal determine which
inputs must be published; evaluated values do not replace dependencies.

A Face or Reference identifies its exact owning Shape3D snapshot.
Named sketch vertices and segments refer to authored geometry, not
unconditionally surviving CAD topology. The SolidCraft topology executor
observes current geometry when a selector requires it. It binds exact
face or edge identities and rejects unsupported, lost or ambiguous
references. It does not infer a general topology guarantee from receiver
history.

Internal sketch relationship references use the existing SketchIR entity
indices and original connected contour or open-chain members. Adjacent
endpoints share an authored vertex; arc centers and sketch-local datums
have distinct roles. Exact source identity is checked before encoding an
owner-local reference. The existing named boundary selectors are separate:
a generated corner fillet is not an authored segment, and its theoretical
vertex is not a physical curve endpoint. No solver binding or public
constraint authoring is added by this internal contract (Change 0413).

Current operation-derived edge selection is bounded: the named modifier
selector follows named edge modifications, while the named Boolean join
selector follows a pure ordered join history with independently realized
operands. These are not a general cut/operation reference contract.
The [S134 investigation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/changes/0348-cut-contour-edge-lineage.md)
demonstrates immediate cut face ancestry and connected opening groups
at the SolidCraft boundary, not a public CBPF selector.

## 5. Planning and execution

One ShapeTranslator owns the dependency and copy schedule for a plan.
Operation-family translators produce typed PlannedCommand records and
explicit target/tool dependencies. The material receiver is a ResultKey,
not a separate command index and role field. Ordinary and selected-role
relative Move share the same transform lowering. The role resolver
realizes the exact owner-local partition producer once. Integer
command-index metadata remains distinct from material binding. Current
tool and fixed-participant bindings use the same ResultKey contract.
The established physical cases use scalar integer keys; role-valued
tools and fixed participants are not newly qualified. Planning does not query SolidCraft.
The plan context retains demanded applied feature spans; it is not a
second history database. The current span can contain several commands
for one authored composed cutter. A pattern binds observed feature names
at execution, not frontend guesses or body names.

```text
SolidCraftBackend
  |-- ParameterExecutor
  |-- SketchExecutor
  |-- SolidExecutor
  |     |-- SketchExecutor
  |     |-- SheetMetalExecutor --> SketchExecutor
  |     |-- TopologyExecutor
  |-- AssemblyExecutor -------> SolidExecutor

All executors --> ExecutionContext --> SolidCraft session
```

The following class diagram connects the authored graph to planning
and owner-local execution. The authored_result association is not a
new result key; it is only the exact Shape3DIR used to produce a plan
step. ResultKey identifies current material in the execution ledger.

```mermaid
classDiagram
class ShapeTranslator {
    plan_model()
}
class PlanContext {
    <<interface>>
    step(index)
    realize(shape, position)
    feature_indices(shape)
}
class PlannedCommand {
    command
    target : ResultKey
    tool : ResultKey
    fixed_targets : tuple
    authored_result : Shape3DIR
    target_demand
    result_role
    bind_material()
    named_source
    named_picks
    operation_sources
}
class ResultRef {
    producer : int
    role : str
}
class Command {
    result_role
    target_demand
    preserves_target_result
    bind(target,tool)
    to_dict()
}
class BodyCommand {
    bind(target,tool)
}
class PrimitiveCommand {
    geometry_parameters()
    creation_parameters()
    to_dict()
}
class Shape3DIR
class SolidExecutor {
    execute(model)
}
class BodyExecution {
    live
    operand(index)
    operands(index)
    fixed_operands(indices)
    record()
    record_roles()
    final(roots)
}
class BodyResponse {
    bodies
    created
    changed
    removed
    changes_only(bodies)
}
class ValidatedTransition {
    identities
    consumed
    feature
    owner_check
}
class TopologyExecutor {
    begin(plan)
    _required
    _named_observed
    _operation_faces
}
class NamedPick
class ObservedPick
ShapeTranslator ..> PlanContext : planning access
ShapeTranslator --> "0..*" PlannedCommand : emits
PlannedCommand --> "1" Command : result semantics and binding
Command <|-- BodyCommand
BodyCommand <|-- PrimitiveCommand
PrimitiveCommand <|-- BoxCommand
PrimitiveCommand <|-- CylinderCommand
PrimitiveCommand <|-- ConeCommand
PrimitiveCommand <|-- SphereCommand
PrimitiveCommand <|-- TorusCommand
PlannedCommand --> "0..1" Shape3DIR : authored result
PlannedCommand ..> ResultRef : role-valued key
PlannedCommand --> "0..*" NamedPick : demands
SolidExecutor --> ShapeTranslator : obtains plan
SolidExecutor ..> BodyExecution : commits validated results per owner
SolidExecutor ..> ValidatedTransition : validates effects before recording
BodyResponse ..> ValidatedTransition : response validation input
SolidExecutor --> TopologyExecutor : one observer
TopologyExecutor ..> PlannedCommand : reads demands
TopologyExecutor --> "0..*" ObservedPick : staged observations
BodyExecution ..> ResultRef : resolves exact roles
```

The backend owns lifecycle, result handles and export coordination.
The execution context owns attempted typed commands, owner-local names
and edit invalidation. The solid executor owns ordered execution and
the BodyExecution ledger. It requests topology or feature observations
only where demanded by the plan. Result normalization and transition
validation are adapter responsibilities. The bound command determines the
shared before/after owner observation demand. Scale and retained Split
Move share the same exact receiver and inventory effect validation;
identity Scale alone may report unchanged geometry. Split retains its
partition effect and fixed-participant cut retains its distinct material
effects. The generic ledger commits validated body and feature identities
together. Each live body handle
belongs to a current ResultKey within its execution owner: an ordinary
producer index or a ResultRef containing the producer index and output
role. Consuming one role does not consume its sibling. A later operation
that retains or reuses a handle does not revive an earlier result, and a
partly consumed complete result cannot resolve as a current complete set.
Historical feature references remain separate. An empty material result
is valid, but an operation with no material result is not a final material
root. Final roots must be disjoint and account for all current bodies. The topology executor stages new observations until
the validated transition commits.
A failed CAD command is not a promise of rollback or safe retry.
Do not retry an already mutated model silently.

The current ledger records one validated material transition (which may
contain disjoint output roles) and optional feature identity per plan
step. A logical operation that needs several CAD commands must retain
the exact ordered feature span. Grouped edge
modification is not an implemented general execution contract.

The session and connector translate typed commands to the runtime
protocol. Scripted connector tests exercise the same adapter boundary.
Backend-specific data never enters the public model IR.

### Registered native section features

The existing RevolvePlan and LoftPlan implement a common adapter plan
for ordered closed sketch dependencies. The SectionFeaturePlanner
owns one explicit translator registration per qualified operation.
Standalone realization and direct Boolean application share those
registrations. The plan retains the original sketches and owns
native command preparation and binding. PlannedCommand stores one
section_feature object. Source tests and execution inspect the same
plan and bind its actual command; there are no family-specific
inspection properties on PlannedCommand.

```mermaid
classDiagram
direction TB
class SectionFeaturePlanner {
    supports(geometry)
    standalone()
    direct()
}
class SectionFeatureTranslator {
    geometry_type
    name
    translate()
}
class SectionFeaturePlan {
    <<abstract>>
    sketch_dependencies()
    named_source_index()
    command_for()
    validate_command()
    bind_sketches()
}
class PlannedCommand {
    command
    section_feature
    target
    expected_name
}
class SolidExecutor
ShapeTranslator --> "1" SectionFeaturePlanner
SectionFeaturePlanner --> "0..*" SectionFeatureTranslator : registry
SectionFeatureTranslator ..> SectionFeaturePlan : creates
SectionFeaturePlan <|-- RevolvePlan
SectionFeaturePlan <|-- LoftPlan
SectionFeaturePlan --> "1..*" SketchIR : original ordered sections
PlannedCommand --> "0..1" SectionFeaturePlan
SolidExecutor --> PlannedCommand : realizes
SolidExecutor ..> SectionFeaturePlan : binds observed section identities
```

The executor creates the exact ordered single-profile sketches once,
using the plan's explicit named source index when present. The actual
plan binds the observed identities to the native command. The common
feature result and projection preflight paths no longer classify
Revolve and Loft separately. ExtrudePlan retains its existing complex
selection, text, projection, datum and reference-extent processing;
the section contract does not imply support for open sweep paths or
unqualified engine commands.

### 5.1 Backend execution flow

The application chooses when to execute. The SolidCraft coordinator
validates model scope and declares parameters before dispatching to
the appropriate executor. A single sketch has a separate result path;
an independent planar profile is rejected until extruded or represented
as a named sketch.

```mermaid
flowchart TD
    Execute["Forge.execute(ModelIR)"] --> Context["SolidCraftBackend: create execution context and executors"]
    Context --> Validate["Validate sheet scope, materials, parameter plan"]
    Validate --> Declare["Declare and verify model parameters"]
    Declare --> Kind{"Root kind?"}
    Kind -->|Single SketchIR| Sketch["Sketch execution"]
    Kind -->|Independent Shape2DIR| Reject["Unsupported operation"]
    Kind -->|Components or placements| Assembly["AssemblyExecutor: definitions, occurrences, local plans"]
    Kind -->|Solids| Solid["SolidExecutor: ShapeTranslator.plan_model"]
    Assembly --> Local["Local solid execution where required"]
    Solid --> Step["Bind target/tool and demanded references"]
    Local --> Step
    Step --> Call["Record and execute typed command"]
    Call --> Check["Observe topology and validate response / transition"]
    Check -->|Invalid| Failure["ForgeError: do not claim a committed transition"]
    Check -->|Valid| Commit["Commit validated BodyExecution and topology bindings"]
    Commit --> More{"More local plan steps?"}
    More -->|Yes| Step
    More -->|No| Finish["Complete local or assembly result"]
    Finish --> Config["Apply requested configuration"]
    Config --> Edits["Apply ordered parameter edits"]
    Edits --> Views["Apply exploded view for assembly if requested"]
    Views --> Result["Remember execution and return Design"]
    Sketch --> Result
```

This diagram condenses operation-specific branches; it is not a claim
that every typed command has the same response shape or that all CAD
mutations can roll back. The actual owners are
[SolidCraftBackend.execute](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft/backend.py),
[SolidExecutor.execute](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft/executors/solid.py),
[ExecutionContext](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft/executors/context.py),
[TopologyExecutor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft/executors/topology.py)
and [BodyExecution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/core/execution.py).
Parameter-edit failure invalidates the execution context; a failed CAD
mutation is not safe to retry on the same body.

## 6. Components, sheet geometry and saved models

### Authored occurrence pose ownership

```mermaid
classDiagram
class OwnerPoses {
    advance(item)
    pose_of(item)
    set_pose(item,pose)
    from_objects(objects)
}
class Pose {
    position
    rotation
    apply(action)
    compose(child)
}
class OccurrenceOperationIR {
    update_poses(poses)
}
OccurrenceOperationIR <|-- OccurrenceIR
OccurrenceOperationIR <|-- PlacementIR
OccurrenceOperationIR <|-- OccurrencePatternIR
OccurrenceOperationIR <|-- JointIR
OwnerPoses --> "0..*" Pose : transient exact identity state
OwnerPoses ..> OccurrenceOperationIR : delegates authored pose effect
OccurrenceIR --> OwnerPoses : snapshot or fresh pose
PlacementIR --> OwnerPoses : ordered pose update
OwnerPoses ..> ComponentIR : initialize identity
AssemblyPlan ..> OwnerPoses : derive native scheduling inputs
RelativePlacementIR ..> OwnerPoses : derive support and child poses
```

Relative placement and backend assembly scheduling fold the same
original owner entries through OwnerPoses. The state is transient;
it stores immutable pose values keyed by exact occurrence identity,
not another history. OccurrenceIR owns copy-time or fresh identity
inheritance. PlacementIR retains authored XYZ for move, rotate and at;
align and on retain only their exact support/child datums and authored
offset. The IR calculates the pose from the preceding owner state, and the
SolidCraft planner consumes that result. No second relative XYZ or rotation
snapshot is stored. Joint and pattern actions do not alter this authored
pre-joint state.
Native placement suppression, scheduling and joint realization remain
backend responsibilities. No new public modeling behavior is added.


The neutral assembly planner owns authored owner-local poses and
dependency ordering. SolidCraft realizes definitions, linked occurrences
and captured placements in their qualified order. Copy-time inheritance
and a fresh instance pose are distinct; observed membership and occurrence
identity must agree with the intended owner. The assembly is not a
general constraint solver.

Sheet-metal rules, sketches, body history and manufacturing observations
have their own executor and validation. Ordinary-solid composition
capabilities must not be assumed for sheets. A folded shape and an
unfolded manufacturing representation are distinct responsibilities.

Saved SolidCraft models retain supported parameter expressions and
feature relations. Editing a saved model uses its CAD regeneration;
CBPF must not silently replay Python to pretend that a parameter edit
was associative. The specific supported edits are defined and measured
by the relevant functional and backend contracts. Drawings, presentation
and export have separate result responsibilities and do not change the
authored geometry contract.

### 6.1 Ordered parameter edits

A model author supplies valid initial geometry, including the original
instance required by a pattern. A sequence of set() calls records edits
to the final model, rather than rerunning its constructor or Python
script. Automatic suppression is available only within its qualified
scope and does not permit arbitrary invalid initial counts.

```mermaid
sequenceDiagram
    participant M as Model author
    participant F as Frontend parameters
    participant I as ModelIR
    participant E as SolidCraft executors
    participant C as CAD runtime
    M->>F: Construct valid initial model
    M->>F: model.set(length_mm=...)
    F->>F: Check final root and append edit intent
    F->>I: Final roots and ordered edit batches
    I->>I: Resolve parameters and expected edit values
    E->>C: Declare parameters and realize original geometry
    loop Ordered edit batches
        E->>C: Apply parameter edit and regenerate
        C-->>E: Changed values and errors
        E->>E: Validate against expected values
    end
    E-->>M: Design result only after successful execution
```

The edit conversion is owned by
[frontend/parameters/edits.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/frontend/parameters/edits.py);
neutral validation by
[ir/parameter_edits.py](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/ir/parameter_edits.py);
execution by
[ParameterExecutor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/src/cbpf/backend/solidcraft/executors/parameters.py).
The native expression translator retains symbolic dependencies in typed
command fields; numeric snapshots obtained through num() are explicitly
different from editable geometry expressions.

## 7. Verification and design changes

A functional specification defines the observable required behavior.
The API defines how a user expresses it. Backend specifications describe
the realization and limitations for a particular CAD system. Verification
defines independent expected outcomes; observed exact-revision results
provide evidence. See [traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/architecture/traceability.md) and [verification
authoring](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/dhf/verification/authoring.md).

Import boundaries and passing individual operations are necessary,
not sufficient, evidence of model composition. Each approved change must
state the affected operation relations, reference lifetime, backend
capability, saved-edit behavior and independent acceptance criteria.
Use the cheapest reliable verification layer, followed by measured
geometry and saved-model checks where the CAD system matters. Review
performance with actual command/query counts and comparable durations.
No passing test may be inferred from a declaration, source inspection or
a different qualified revision.

Design changes need an approved scope and impact assessment before
implementation. Do not add a class or another registry merely for a
directory structure or to work around an unqualified case. Keep
historical decisions in Changes and immutable accepted records.


### 7.1 Remaining domain ownership review (S185)

The first common operation model did not remove all concrete family
decisions. A second review distinguished neutral operation policies,
result-role semantics, and genuinely geometry-specific translation.

The candidate now delegates material continuation restriction to the
exact operation or selected output role. The OperationCollection
uses the same receiver walk for restricted origin resolution; a
selected partition retains its own result identity. Feature naming,
feature-repeat eligibility and named feature face availability are
queried from the producing operation. These policies retain existing
eligibility; they do not prove CAD support for additional operations.

| Responsibility | Owner | Remaining review |
| --- | --- | --- |
| Material restriction and dependency | Exact operation or output role; OperationCollection traversal; Shape3DIR reference and result metadata validation; component material ownership consumes the restriction | Distinguish remaining placement eligibility from material continuation and observed support. |
| Authored feature naming and repeat eligibility | Shape3DOperationIR and applicable overrides, including exact name-eligible receiver and common repeat eligibility | Retain separate SolidCraft command eligibility and observed feature identity. |
| Named feature face availability and join sources | Producer declares eligibility; OperationCollection resolves exact named snapshots and ordered join operands | Observed topology remains a separate backend responsibility; mixed operation/profile selection reuses its resolved contour boundary. |
| Origin, center, frame and orientation | Operation-owned associative datum, PrimitiveGeometryIR, PrimitivePlacementIR and Shape3DIR coordinate composition | Review remaining absolute-position and analytic frame guards; do not equate authored support with observed CAD geometry. |
| Complete and selected material sets | SplitIR, SplitSideIR, JointCutIR and execution result keys | Audit identity, consumption, ownership and all multi-result paths. |
| Backend planning | ShapeTranslator and operation-family translators; shared section planning and original receiver snapshots for stable source checks | Inspect remaining observed topology and solver binding decisions separately from neutral ownership. |
| Sketch and Component | Common OperationIR and OperationCollection views; sketch-local addresses; occurrence-owned chronology and shared owner poses | Geometric constraints use the common operand view; solver binding and assembly realization remain adapter responsibilities. |

#### Geometry and assembly operation ownership

Geometry construction and assembly placement are separate responsibilities.
A SketchIR contains local planar geometry and sketch relationships. A
Shape3DIR retains its solid producer, which may refer to a SketchIR as
a construction source. ComponentIR contains completed solid roots,
nested component definitions and occurrence actions. It does not contain
a SketchIR as an independent component member.

**Geometry and sketch operations**

```mermaid
classDiagram
class OperationIR {
    <<abstract>>
    operands() OperandCollection
}
class Shape3DOperationIR
class ExtrudeIR
class ShapeIR
class Shape2DIR
class Shape3DIR
class Boolean2DIR
class Move2DIR
class Copy2DIR
class Mirror2DIR
class OperandCollection
class SketchIR {
    entities
    patterns
    projections
    dimensions
    operations
    operation_source()
}
class SketchOperationIR {
    source : LocalSourceIR
    operands()
    validate_source()
    allows_copy_as_source()
    to_dict()
}
class LocalSourceIR {
    kind
    index
    resolve()
}
class RectangularPatternIR
class CircularPatternIR
class SketchMirrorIR
class OperationCollection {
    <<abstract>>
    ordered()
    index_of()
}
class ShapeOperationCollection {
    snapshots()
    offsets(targets)
    resolve_refs(refs)
}
class OrderedOperationCollection {
    items
    ordered()
}
ShapeIR <|-- Shape2DIR
ShapeIR <|-- Shape3DIR
Shape2DIR <|-- Boolean2DIR
Shape2DIR <|-- Move2DIR
Shape2DIR <|-- Copy2DIR
Shape2DIR <|-- Mirror2DIR
Shape3DIR --> Shape3DOperationIR : producer
Shape3DOperationIR <|-- ExtrudeIR
ExtrudeIR --> "0..1" SketchIR : sketch source
SketchIR --> "0..*" Shape2DIR : planar entities
OperationIR <|-- Shape3DOperationIR
OperationIR <|-- Boolean2DIR
OperationIR <|-- MoveIR
MoveIR <|-- Move2DIR
OperationIR <|-- Copy2DIR
OperationIR <|-- Mirror2DIR
OperationIR <|-- SketchOperationIR
OperationIR ..> OperandCollection : derived view
SketchIR --> "0..*" SketchOperationIR : exact ordered operations
SketchOperationIR --> "1" LocalSourceIR : local source
SketchOperationIR <|-- RectangularPatternIR
SketchOperationIR <|-- CircularPatternIR
SketchOperationIR <|-- SketchMirrorIR
OperationCollection <|-- ShapeOperationCollection
OperationCollection <|-- OrderedOperationCollection
Shape3DIR ..> ShapeOperationCollection : receiver history
SketchIR ..> OrderedOperationCollection : existing copy operations
```

**Component definitions and assembly operations**

`frontend/construction/component.py` owns temporary component scope and
completed definition construction. The original solid and child definition
objects and ordered placement/joint actions enter `ComponentIR` directly.
The temporary root collection is released when the context exits, including
on failure; a completed definition is registered only after validation.
Typed configuration, presentation, anchors and parameter edits remain with
the completed component. Both explicit copy and cached instance creation
register a linked occurrence through the same construction function. The
owner-local definition cache and pose-inheritance distinction are unchanged.
The shared `_Placement` implementation delegates to `operations/placement.py`;
that module constructs ordered `PlacementIR` actions and `JointIR` with the
exact target and endpoints. Named assembly definitions, unnamed sibling
selection and terminal occurrence-pattern restrictions remain distinct.

The frontend handles share placement behavior, not geometry inheritance.
A named Assembly is a Component definition. An unnamed sum only selects
existing siblings; it does not allocate another physical occurrence.

```mermaid
classDiagram
direction TB
class _Placement {
    <<abstract>>
    +to_ir()
    +copy()
    +move()
    +rotate()
    +at()
    +attach()
    +align()
    +on()
}
class Component {
    +__enter__()
    +__exit__()
    +to_ir()
}
class Occurrence {
    +to_ir()
}
class Assembly
class AuthoringScope
class Shape3D
class ComponentIR
class OccurrenceIR
class PlacementIR
class JointIR
_Placement <|-- Component
_Placement <|-- Occurrence
Component <|-- Assembly
Component ..> AuthoringScope : temporary construction roots
AuthoringScope ..> Shape3D : current local geometry
Component --> "0..1" ComponentIR : completed definition
Occurrence --> "1" OccurrenceIR : linked occurrence
Assembly --> "0..*" _Placement : unnamed sibling selection only
_Placement ..> PlacementIR : ordered placement action
_Placement ..> JointIR : exact joint endpoints
```

The neutral assembly model retains original definition and occurrence
objects. It does not depend on frontend handles or their temporary scope.

```mermaid
classDiagram
class ComponentIR {
    objects
    operations
}
class Shape3DIR
class OperationIR
class OperandCollection
class OperationCollection
class OrderedOperationCollection {
    items
    ordered()
}
class OccurrenceOperationIR {
    <<abstract>>
    operands()
    validate_in_owner()
    to_owner_dict()
}
class _OwnerChronology {
    objects
    identities
    seen
    labels
    joint_names
    joint_members
    placed
    patterned
    register_occurrence()
}
class OccurrenceIR {
    source
    inherit_pose
}
class OccurrencePatternIR {
    source
    count
    spacing
    direction
}
class PlacementIR
class JointIR
ComponentIR --> "0..*" Shape3DIR : owned solid roots
ComponentIR --> "0..*" ComponentIR : nested definitions
ComponentIR --> "0..*" OccurrenceOperationIR : ordered actions
OperationIR <|-- OccurrenceOperationIR
OperationIR ..> OperandCollection : derived view
OperationCollection <|-- OrderedOperationCollection
ComponentIR ..> OrderedOperationCollection : existing occurrence actions
OccurrenceOperationIR <|-- OccurrenceIR
OccurrenceOperationIR <|-- OccurrencePatternIR
OccurrenceOperationIR <|-- PlacementIR
OccurrenceOperationIR <|-- JointIR
OccurrenceOperationIR ..> _OwnerChronology : validates local participants
ComponentIR ..> _OwnerChronology : transient validation
OccurrenceIR --> "0..1" ComponentIR : direct source
OccurrenceIR --> "0..1" OccurrenceIR : linked source
OccurrencePatternIR ..> OccurrenceIR : may repeat occurrence
OccurrencePatternIR ..> ComponentIR : may repeat identity occurrence
```

The two domains reuse OperationIR, OperandCollection and OperationCollection.
These are shared interfaces for inspecting operations, not a shared
geometry or assembly hierarchy. Only Shape3DOperationIR describes
solid material receiver lineage.

| Domain | Identity and operation scope | Responsibilities and limits |
| --- | --- | --- |
| Shape2D | Planar primitives have no operation history. Boolean2DIR, Move2DIR, Copy2DIR and Mirror2DIR retain original operands and expose their operation history through OperationCollection. Copy starts an independent history; Mirror continues its source history. | Open paths remain geometry but are not valid material profiles. Both standalone and sketch-owned contours retain the same operation classes. |
| Sketch | Current Shape2DIR expression per local index, ordered SketchOperationIR instances, typed driving dimensions, constraints and projection operands | Relationship validation and observed solver binding remain distinct from the copy-operation history. |
| Shape3D | Exact immutable result snapshots, Shape3DOperationIR producer, role-aware operands, authored associative support and exact applied-operation references | The IR owns authored frames and lineage; the backend owns observed topology and multi-result realization. |
| Component | Ordered occurrence operations, exact operands, owner-indexed serialization, shared chronology and pose fold; separate definition identity | The assembly executor realizes physical occurrences and enforces supported joint and pattern capabilities. |

The component material-ownership walk now uses the same declared
material restriction as the shape history. Its special SplitSideIR
branch remains responsible for paired output-role accounting and exact
owner identity. It is not a second operation classification system.
The adapter's supported geometry and command families remain explicit.

Explicit geometry dispatch remains valid where the CAD command or datum
genuinely differs. The shared operation interfaces do not replace the
concrete geometry and relationship validation.

The sketch operation contract is separate from solid receiver history:
a sketch operation refers to an owner-local entity or an earlier operation.
SketchIR exposes the original operation tuple and resolves exact source
identity; LocalSourceIR owns index resolution; each operation validates
its resolved source. The rectangular operation retains the existing
circle-only omitted-grid rule and refuses a subsequent copy of an
omitted grid. The SolidCraft translator explicitly refuses a neutral
subtype without a supported command mapping. The existing public API
and serialized sketch pattern sequence are unchanged; local source addresses
use `kind: entity` or `kind: operation` and the corresponding local index.

The planar entity contract is an abstract subtype of Shape2DIR, not an
operation. SketchIR stores current Shape2DIR expressions at stable local
indices, including one open PathIR for a standalone open sketch. Open and
closed paths have the same vertices and segments; only closed paths are
material profiles. Boolean expressions and moved open paths are rejected
from this collection. The open_path property derives the existing open
role without maintaining a separate stored path.

Move2DIR retains the original source and displacement. It calculates
coordinates through the entity's typed with_position method. Copy2DIR
and Mirror2DIR retain their source contour and use the shared reflection
calculation in PathIR. The same operations are used inside and outside
a sketch. Copy allocates a separate owner slot; in-place Mirror and
Move update the current expression in the existing slot. Each expression
has its own history. SketchIR.operations contains only sketch-level
operations, including associative patterns and mirrors.

SketchIR.entity_source(index) returns the exact current expression.
SketchIR.entity_geometry(index) calculates the positioned entity when
needed by relationship validation or a CAD translator. No second stored
geometry collection is maintained. Named references use the exact contour,
copy or mirror operation as their owner and obtain names from its
original contour definition. Move preserves that named-reference identity.
Sketch-owned handles store only their owner and index. PathIR returns false
from is_profile_expression() when open, so it remains ineligible for Boolean
and extrusion material operations. Open path references and driving seeds use
entity index zero, not a special open-chain address. SolidCraft dispatches both
connectivities through PathTranslator, with separate closed and open command
branches preserving the existing command sequences.

```mermaid
classDiagram
direction LR
ShapeIR <|-- Shape2DIR
ShapeIR <|-- Shape3DIR
Shape2DIR <|-- Entity2DIR
OperationIR <|-- Boolean2DIR
OperationIR <|-- Copy2DIR
OperationIR <|-- Mirror2DIR
OperationIR <|-- MoveIR
MoveIR <|-- Move2DIR
Shape2DIR <|-- Copy2DIR
Shape2DIR <|-- Mirror2DIR
Shape2DIR <|-- Boolean2DIR
Shape2DIR <|-- Move2DIR
Entity2DIR <|-- Rectangle2DIR
Entity2DIR <|-- Circle2DIR
Entity2DIR <|-- PathIR
PathIR *-- PathVertexIR
PathIR *-- LineSegmentIR
PathIR *-- ArcThroughSegmentIR
PathIR *-- TangentArcSegmentIR
Entity2DIR <|-- RoundedRectangle2DIR
Entity2DIR <|-- Ellipse2DIR
Entity2DIR <|-- RegularPolygon2DIR
Entity2DIR <|-- StraightSlot2DIR
Entity2DIR <|-- CurvedSlot2DIR
Entity2DIR <|-- Text2DIR
SketchIR --> "0..*" Shape2DIR : current entity expressions
Boolean2DIR --> "2" Shape2DIR : original operands
Move2DIR --> "1" Shape2DIR : original source
Copy2DIR --> "1" Shape2DIR : original source
Mirror2DIR --> "1" Shape2DIR : original source
class Entity2DIR {
    <<abstract>>
    position
    with_position(position)
    translated(x,y)
}
```

The occurrence owner no longer contains one validation and serialization
branch for each operation family. The actions validate their own
participants against the transient local chronology. Definition
registration and recursive uniqueness remain owner responsibilities.
The authored objects retain their original fields and serialized indices;
unknown neutral actions fail explicitly in assembly planning.

### Object instance example across domains

```mermaid
flowchart LR
    Part["part : ComponentIR"] --> Stock["stock : Shape3DIR"]
    Stock --> Cut["cut : BooleanIR"]
    Cut --> Receiver["receiver : Shape3DIR"]
    Cut --> Tool["tool : Shape3DIR"]
    Assy["assembly : ComponentIR"] --> Part
    Assy --> Copy["copy : OccurrenceIR"]
    Assy --> Move["move : PlacementIR"]
    Copy -->|source| Part
    Move -->|target| Copy
    Sketch["sketch : SketchIR"] --> Mirror["mirror : SketchMirrorIR"]
    Mirror --> Address["source : LocalSourceIR"]
    Address -.->|resolved in sketch| Seed["seed : Circle2DIR"]
    Sketch --> Seed
```

All three operations expose their operands through the same abstract
contract. Their owners expose the same read-only OperationCollection
interface for ordered access and unique identity lookup. The solid
collection derives its sequence from receiver history; the other two
retain their existing ordered owner data. No second stored operation
graph is introduced. Only the solid cut has a material receiver; the
linked copy does not consume its definition, and the sketch address is
resolved inside its exact owner. Explicit planar operations also implement the operand contract:
Boolean2DIR retains both original profiles and Move2DIR its source
expression. Shape2DIR.operations follows the Boolean receiver or Move source,
not the independent Boolean tool. It returns the original operations in order,
without another stored history. Primitive planar geometry remains geometry,
not an operation. The diagrams describe the candidate code, not a new public
modeling API.

### Related sketch seed and projection ownership

Closed sketch entities expose their original solver seed values
through the existing Entity2DIR contract; the default refuses
unsupported entities. Circle and PathIR provide their original
coordinates; PathIR provides the corresponding values for open and closed paths.
Straight and three-point arc segments supply only their own
additional coordinates. The relationship owner checks that all
contributed values are numeric, without evaluating away scalar
dependencies. Generated corner fillets and tangent-arc seeds retain
their existing refusal.

SketchProjectionIR implements OperationIR and exposes the
original source shape and curve address as operands. It reuses exact
curve-member resolution with dimensions and geometric constraints.
The existing projection source and curve restrictions remain;
projections do not enter the copy-operation chronology. SolidCraft
still owns observed projection binding and verification.

### Driving dimension ownership

```mermaid
classDiagram
OperationIR <|-- SketchDimensionIR
SketchDimensionIR <|-- SketchLengthDimensionIR
SketchDimensionIR <|-- SketchAngleDimensionIR
SketchDimensionIR <|-- SketchCoordinateDimensionIR
SketchIR --> "0..1" SketchDimensionsIR : relationships
SketchDimensionsIR --> "0..*" SketchDimensionIR : exact ordered dimensions
SketchDimensionsIR --> "0..*" SketchGeometricConstraintIR : ordered constraints
SketchDimensionsIR --> "0..*" SketchReferenceIR : anchors
SketchDimensionIR --> "1" SketchReferenceIR : original local target
SketchGeometricConstraintIR --> "0..2" SketchReferenceIR : original operands
SketchGeometricConstraintIR --> "0..1" ProjectedCurveReferenceIR : projected operand
OperationIR <|-- SketchGeometricConstraintIR
OperationIR <|-- SketchProjectionIR
SketchIR --> "0..*" SketchProjectionIR : linked source curves
SketchProjectionIR --> "1" Shape3DIR : original source
SketchProjectionIR --> "1" SketchReferenceIR : original curve
class SketchDimensionIR {
    operands()
    unit()
    validate_target(sketch)
    register_target(sketch,seen)
}
class SketchGeometricConstraintIR {
    kind
    references : tuple
    operands()
    validate(sketch)
}
```

The geometric constraint stores one or two original references,
including at most one projected curve for the supported point-on-curve
case. Constraints, projections and driving dimensions implement the
same OperationIR operand view without storing a second copy
of their typed inputs. None of these relationships is added to the
existing sketch copy-operation chronology.

The relationship collection validates shared seed and owner rules.
Each driving dimension owns its target eligibility and conflict
category. Exact curve-member resolution is shared with geometric
constraints; the reference retains its existing relative address.
The SolidCraft adapter binds anchors, driving dimensions and geometric
constraints against one validated inventory of original and projected
curves. It executes the bound commands in authored solver order and
checks the returned identities, values and nonredundant solved state.
An unknown neutral dimension is not translated.
Existing geometric relationship types and their solver restrictions
are unchanged; this does not enable a new public constraint API.

The original sketch curve supplies its relationship classification through
`solver_curve_kind()`. Size and angle dimensions and geometric constraints
use that query after exact curve resolution. Each relationship retains its
own compatibility and conflict rules. Unsupported ellipse and tangent-arc
relationships, projection scope and SolidCraft binding remain unchanged.

### 7.2 Frontend solid creation and operation ownership

Extrusion construction previously existed in both Sketch and Shape2D.
The frontend extent module converted inputs, but neither caller used a
common operation constructor. Loft and the material application
protocol also occupied unrelated root-level modules.

The S185 implementation groups operation-specific owners under frontend/operations/.
The prepared Shape3DOperationIR remains the operation object; there is no
second mutable frontend operation graph. Public Sketch.extrude(),
Shape2D.extrude(), Sketch.revolve() and Loft() retain their signatures.
Sketch sheet creation and contour flange also use the existing material
commit path. The public methods delegate authored-input conversion and source validation
to the operation modules. Sheet creation and contour flange share one sheet-rule
constructor; fold, edge flange, hem, path flange and perforate share the receiver
check. Edge flange and hem use the same edge selection conversion.
create_solid() in frontend/shapes/shape3d.py wraps the original operation
in Shape3DIR and delegates to the atomic material application commit. That commit
owns root consumption, exact owner identity and feature capture.
A new frontend factory does not bypass this transaction.

```mermaid
sequenceDiagram
    participant F as Public Sketch or Shape2D
    participant E as operations.extrusion
    participant O as ExtrudeIR
    participant C as shape3d.create_solid
    participant A as shape3d._commit_application
    F->>E: Authored owner, extent and public selection
    E->>E: Check owner and normalize inputs
    E->>O: Construct and validate operation
    E->>C: Original operation and participant
    C->>A: Shape3DIR and exact consumed roots
    A->>A: Prepare capture and register atomically
    A-->>F: Shape3D with original producer
```

| Module | Responsibility |
| --- | --- |
| operations/application.py | Operand protocol, prepared Application contract, Boolean and joint-cut preparation, and exact receiver-chain validation |
| shapes/shape3d.py | Adapt a prepared solid operation to the existing atomic material commit |
| operations/extrusion.py | Planar and sketch extrusion authoring, shared extent/reference conversion and exact profile selection |
| operations/revolve.py | Completed sketch, axis and sweep conversion |
| operations/transforms.py | Solid transforms, Split-side activation and shared datum ownership checks for Attach, Align and On |
| operations/modifiers.py | Fillet, Chamfer, Draft, Shell and Split construction; exact edge/face and material ownership |

Configuration and parameter edits retain their existing typed owners in
`frontend/configuration.py` and `frontend/parameters/edits.py`. Body naming,
material and appearance retain the existing typed IR and material commit;
these metadata operations do not need a new construction owner.
| operations/loft.py | Existing public Loft factory and exact ordered section validation |
| operations/sheet_metal.py | Sheet creation, shared rule and receiver validation, and typed sheet operation construction |

The root exports retain Loft and ToObject. The existing
cbpf.frontend.operations imports retain the original protocol and
application identities through the package initializer. The new
source inventory in the [R6 review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21bf1f54d3566db387a5cbcf36e35145aee9f0d7/docs/notes/planning/s185-source-ownership-inventory.md)
records the baseline tree and explicitly distinguishes inspected
modules from path-only inventory. Remaining reference organization,
placement, sketch, component and backend work is open.

## 8. Source organization improvement program

The current architecture separates the major layers, but physical module
ownership is not yet consistent within them. The frontend Shape3D
implementation in shapes/shape3d.py still has multiple responsibilities. The Sketch
module now separates its construction scope and mutable entity storage;
open and closed paths share one definition; selection handles remain pending
their existing planned changes.
See [Sketch ownership](#24-sketch-ownership-current-implementation).
The ir/shape.py module still combines body, operation, placement and
reference responsibilities. These are known structural debts, not evidence
that the desired decomposition is already implemented.

The [active source-organization issue](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)
owns the migration plan. Update the implementation and the architecture
description together when a boundary changes. Derive each target directory
map from actual dependencies, not from a hypothetical class hierarchy.
Avoid generic mixins, duplicate registries, compatibility modules without
a real consumer and directories without an identifiable owner. The former
backend execution, reference, session and two stub transport forwarding
modules are removed. Their implementations reside in backend.core; the
public backend contract and SolidCraft package exports remain unchanged.

Preserve public authored API, serialized intent, diagnostics, test IDs, CAD
command sequences and qualified geometry during a source relocation.
Check moved definitions and object identity before exact-head qualification.
Do not mix new modeling behavior with a structural migration. Accepted
snapshots are not changed.
