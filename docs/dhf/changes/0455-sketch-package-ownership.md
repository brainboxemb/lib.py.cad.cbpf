# Change Request 0455 — Shape, Sketch and model construction

**Status:** Implemented and accepted on DEV and MAIN; see PR #1133, promotion PR #1149 and the [completion review](../history/reviews/change0455-model-construction.md).  
**Category:** Architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`  
**Implementation:** [PR #1133](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1133)

## 1. Purpose

The baseline library uses separate classes for planar and solid geometry. The class called Shape represents only solids. Sketch also contains code for constructing paths and solids.

This change has three objectives:

- Use consistent names and class hierarchies for 2D and 3D geometry.
- Record modeling operations in the IR instead of replacing their input geometry with calculated coordinates.
- Keep model construction, geometry definitions and CAD execution separate.

The public modeling methods and existing CAD capabilities must remain available. Change an existing implementation rather than keep two versions of it. Do not add a new CAD capability unless it is approved separately.

## 2. Scope and implementation order

| Step | Scope | Dependency |
| --- | --- | --- |
| [A01](#a01--frontend-shape-classes) | Frontend classes and API names | Baseline |
| [A02](#a02--ir-geometry-classes) | IR geometry and operation classes | A01 |
| [A03](#a03--operation-ownership-history-and-ir-evaluation) | Operation ownership, history and IR evaluation | A02 |
| [A04](#a04--builder-and-primitive-creation) | Primitive construction and result registration | A01–A03 |
| [A05](#a05--sketch-construction) | Sketch construction and ownership | A03–A04 |
| [A06](#a06--paths) | Open and closed paths | A03, A05 |
| [A07](#a07--patterns-and-references) | Patterns and local references | A03, A05–A06 |
| [A08](#a08--solid-operations) | Solid operation functions | A03–A07 |
| [A09](#a09--components-and-occurrences) | Component construction and placement | A03–A04 |
| [A10](#a10--compiler-and-backend) | Compiler, backend and final verification | A01–A09 |

Update consumers together with their owning classes. A10 is not a place to
postpone corrections required by earlier steps. Coordinate the sketch
reference rules in A03.13 and A07 before changing local addresses.
The PR records implementation progress and test results; this Change
Request defines the intended change, dependencies and acceptance criteria.

## 3. Design overview

### 3.1 Geometry and work areas

| Class | Purpose |
| --- | --- |
| `Shape` | Common frontend base with `to_ir()`. |
| `Shape2D` | Geometry in a plane, including open paths and closed regions. |
| `Shape3D` | Solid geometry and its modeling methods. |
| `Sketch` | Work area for drawing geometry on a plane. |
| `Component` | Definition containing solids and component placements. |
| `Occurrence` | Placement of an existing component definition. |

Sketch and Component are not shapes. A circle is a Shape2D whether it is drawn independently or inside a Sketch. A profile is a closed region suitable for an operation such as extrusion; not every Shape2D is a profile.

```mermaid
classDiagram
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Shape2D <|-- Circle2D
    Shape2D <|-- Rectangle2D
    Shape3D <|-- Box
    Shape3D <|-- Cylinder
    Sketch --> Shape2D : collects
```

Component construction and assembly placement belong to a separate part of
the model. A component owns solids and component placements; a sketch is
a geometric construction source for a solid operation, not a component
or an assembly member.

```mermaid
classDiagram
    Component --> Shape3D : contains solids
    Component --> Component : nested definitions
    Component --> Occurrence : contains placements
    Occurrence --> Component : definition
```

### 3.2 Model construction

```mermaid
flowchart LR
    API["Python modeling methods"] --> Build["Construction functions"]
    Build --> IR["IR definitions"]
    IR --> Model["Compiler / ModelIR"]
    Model --> Backend["CAD backend"]
    API -.-> IR
```

- Frontend: accept user arguments and provide access to the resulting IR.
- Construction functions: convert arguments, create typed IR and register the result.
- IR: store geometry, parameters, references and operations.
- Compiler: collect the existing definitions into ModelIR.
- Backend: translate ModelIR into CAD commands and execute them.

Use ordinary typed functions for individual modeling operations. Sketch and Path need temporary builders because their construction may take several calls. Component continues to use the existing authoring scope. Do not introduce a second model or root registry.

The frontend creates and registers IR definitions. It does not replace a Move with the calculated position. The IR calculates positions, orientations or other geometry properties when a consumer needs them. These calculations retain symbolic parameters and do not modify the model. The compiler collects and validates the IR. The backend decides how to execute the operations in CAD. For example, it may create a moved primitive directly at its final position. A separate optimizer is not required for this change.

### 3.3 Workplanes

Keep the existing Plane, ConstructionPlaneIR, Reference, Face and SketchDimensionsIR types. A Sketch stores geometry in local XY coordinates and a plane or support that places it in 3D. A Move inside a sketch moves the selected geometry, not the workplane.

Extrusion accepts a completed SketchIR or an independent closed Shape2DIR expression. Keep the existing default XY behavior for independent geometry and preserve explicit workplanes and parameter relationships. No new solver, workplane base class or public constraint API is required.

### 3.4 Reference implementations

The following sources were reviewed for the original design. CBPF constructs a model for a CAD backend; it is not itself a geometric kernel.

| Source | Relevant design |
| --- | --- |
| build123d [composite.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/topology/composite.py), [build_sketch.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_sketch.py), [build_common.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_common.py) | Curve, Sketch and Part use common geometry classes. BuildSketch manages construction. |
| build123d [operations_generic.py](https://build123d.readthedocs.io/en/stable/_modules/operations_generic.html) | Common operation functions select the appropriate geometric implementation. |
| CadQuery [shapes.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/occ_impl/shapes.py), [sketch.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/sketch.py), [cq.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/cq.py) | Geometry classes are separate from the Sketch and Workplane construction interfaces. |
| PythonSCAD [pyopenscad.h](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/pyopenscad.h), [py_extrude.cc](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/py_extrude.cc) | The Python object refers to a construction node. Extrusion creates a new node referring to its source. |

## 4. Implementation steps

### A01 — Frontend Shape classes

#### A01.01 — Common Shape base

- Add an abstract `Shape` with `to_ir()` only.
- Rename the former solid Shape to `Shape3D`. Keep `Shape2D` concrete.
- Move the three classes into `frontend/shapes/`.
- Keep Sketch separate. Its package move belongs to A05.
- Remove old internal imports rather than add forwarding files.

The compiler can recognize both geometry types through Shape. Solid-only checks for Boolean operations, Split, material, configuration and Component roots must use Shape3D. Planar Boolean operations must reject a whole Sketch.

Keep public constructors and methods such as Box, Circle2D and Sketch unchanged. Check external imports before release.

#### A01.02 — Solid result creation

- Delete `frontend/operations/creation.py`.
- Move `create_solid()` into `frontend/shapes/shape3d.py` beside `_commit_application()`.
- Update Extrude, Loft and Sketch callers and the material-authoring tests.
- Keep the existing atomic registration, feature capture and rollback behavior.

The removed module only forwarded the call. A04 will review the final location of these two functions together.

#### A01.03 — API names and website

The Body API category describes methods of Shape3D. Body is a valid CAD term, but there is no separate frontend Body class.

Move all eleven records from `api/modeling/body/` to `api/modeling/shape3d/`:

| Current API record | Target API record | Existing Python member |
| --- | --- | --- |
| body.configure | shape3d.configure | Shape3D.configure |
| body.copy | shape3d.copy | Shape3D.copy |
| body.face | shape3d.face | Shape3D.face |
| body.feature-suppress-when | shape3d.feature-suppress-when | Shape3D.feature_suppress_when |
| body.name | shape3d.name | Shape3D.name |
| body.rename | shape3d.rename | Shape3D.rename |
| body.segments | shape3d.segments | Shape3D.segments |
| body.set | shape3d.set | Shape3D.set |
| body.vertices | shape3d.vertices | Shape3D.vertices |
| body.with-appearance | shape3d.with-appearance | Shape3D.with_appearance |
| body.with-material | shape3d.with-material | Shape3D.with_material |

Use `shape3d/` for the current Shape3D overview and API category. Update the bindings, specifications, verification links, operation inventory, website links and browser tests. Retain the old route only when rendering historical API inventories. Do not duplicate active API records.

#### A01.04 — Verification criteria

Verify the frontend hierarchy, compiler root recognition, component and
Split ownership, atomic registration and rollback. Check the API category
and generated links, including the Shape3D page in Chromium. Check external
catalog imports before release. No change to measured geometry is intended.

### A02 — IR geometry classes

#### A02.01 — Geometry class names

| Previous class | Target class | Purpose |
| --- | --- | --- |
| ShapeIR (solid dataclass) | Shape3DIR | Solid geometry, producer, position and metadata. |
| — | ShapeIR | Abstract geometry base with to_dict(). |
| ProfileIR | Shape2DIR | Base for planar geometry, including open paths. |
| SketchEntityIR | Entity2DIR | Planar geometry with a local position. |

Keep SketchIR separate from ShapeIR. Keep the existing solid geometry and position fields. Update ComponentIR, ModelIR, extrusion, reference and parameter consumers to use the correct concrete type.

#### A02.02 — Operation classes

| Previous class | Implemented class | Purpose |
| --- | --- | --- |
| AuthoredOperationIR | OperationIR | Common operands() interface. |
| OperationIR (solid producer) | Shape3DOperationIR | Solid result construction, history and material rules. |

SketchOperationIR and OccurrenceOperationIR continue to use OperationIR. Retain OperandCollection and OperationCollection. Do not store a second operation tree.

Circle2DIR and other planar primitives describe geometry. They do not inherit OperationIR. A planar Boolean or Move expression represents both a shape and the operation that produced it; one object implements both interfaces.

```mermaid
classDiagram
    ShapeIR <|-- Shape2DIR
    ShapeIR <|-- Shape3DIR
    Shape2DIR <|-- Entity2DIR
    Shape2DIR <|-- Boolean2DIR
    Entity2DIR <|-- Circle2DIR
    Entity2DIR <|-- Rectangle2DIR
    OperationIR <|-- Boolean2DIR
    OperationIR <|-- Shape3DOperationIR
    OperationIR <|-- SketchOperationIR
    OperationIR <|-- OccurrenceOperationIR
    Shape3DIR --> Shape3DOperationIR : producer
    OperationIR --> OperandCollection
```

#### A02.03 — Validation and serialization

- Use `is_profile_expression()` to reject open paths as closed material regions.
- Keep SketchIR as a separate extrusion source.
- Validate both operands of Boolean2DIR.
- Remove the old class names and aliases; update exported IR classes, type checks, imports and inspection metadata.
- Preserve unaffected JSON fields. Do not add JSON objects for abstract base classes.

The separate path types remain until A06. A03 replaces the old Move classes.

#### A02.04 — Verification criteria

Verify class inheritance, closed/open profile admission, exact operand
identity, ordered solid operations and absence of retired class names in
active imports, API bindings and inspection metadata. Preserve unaffected
JSON and existing geometry behavior. No new CAD operation is required.

### A03 — Operation ownership, history and IR evaluation

#### A03.01 — Remove AuthoredOriginIR

Move `origin_coordinates()` to Shape3DOperationIR. If the operation supplies no origin, Shape3DIR uses its own position.

SourceOperationIR obtains its origin from the source shape. BooleanIR, ScaleIR and PrimitivePlacementIR keep their existing origin calculations. Remove the old AuthoredOriginIR type check.

#### A03.02 — Rename RigidDatumOperationIR

Rename RigidDatumOperationIR to DatumPreservingOperationIR. The class keeps a geometric reference associated with its source object.

- Move translates the reference point.
- Rotate rotates the point and its coordinate system.
- Rename leaves the point and coordinate system unchanged.

Retain SourceOperationIR and the existing rules for supported datums and restricted material results.

#### A03.03 — Common MoveIR class

Add MoveIR with the original source and displacement. It implements OperationIR. Keep XY and XYZ validation in the respective concrete classes.

#### A03.04 — Move2DIR and Move3DIR

Replace ProfileMoveIR with Move2DIR and BodyMoveIR with Move3DIR. Move2DIR is a planar expression; Move3DIR produces a solid result and preserves its associative datum rules.

```mermaid
classDiagram
    OperationIR <|-- MoveIR
    OperationIR <|-- Shape3DOperationIR
    Shape3DOperationIR <|-- SourceOperationIR
    SourceOperationIR <|-- DatumPreservingOperationIR
    MoveIR <|-- Move2DIR
    MoveIR <|-- Move3DIR
    Shape2DIR <|-- Move2DIR
    DatumPreservingOperationIR <|-- Move3DIR
    Move2DIR --> Shape2DIR : source
    Move3DIR --> Shape3DIR : source
```

Keep PlacementIR for component and occurrence placement. Reuse coordinate validation, not the geometry result type. Rotation, mirror and scale retain their own parameters.

#### A03.05 — JSON and API inspection names

| Old JSON type | New JSON type |
| --- | --- |
| profile_move | move2d |
| body_move | move3d |

Update expected example IR, API evidence and test assertions. Do not emit both names or introduce compatibility aliases. Check A01 and A02 as well: frontend classes and abstract IR bases do not require new JSON objects. Solid inspection references use Shape3DIR.

#### A03.06 — Retain literal primitive moves in IR

Allow explicit Move3DIR objects to refer to an analytic primitive, for example a Box. Keep the original primitive, anchor and each nonzero displacement.

```mermaid
flowchart LR
    A["BoxIR"] --> B["Move3DIR: X +4 mm"]
    B --> C["Move3DIR: Y -2 mm, Z +5 mm"]
```

The IR can calculate the final primitive position from these objects. SolidCraft can create the Box directly at that position when no intermediate result or metadata requires a separate CAD operation. The original IR still contains both moves. Keep ordered native moves when the intermediate result is needed.

Verify the original Box and Move objects, anchors, cardinal reference
points and the single Box creation command. Replace the former rejection
of explicit literal primitive moves with checks for this contract.

#### A03.07 — Operation history belongs to the object

Establish the common rule for every geometry and operation type.

- ShapeIR exposes `operations` through the existing OperationCollection interface.
- Shape2DIR obtains its operations from the original expression and its input references. A primitive without a producing operation has an empty history.
- Shape3DIR already has an operation collection. Retain its exact receiver history and the existing rules for creation operations, independent copies, Split results and feature selection.
- An operation retains its original operands through OperationIR.operands(). A Boolean has a receiver and tool; a Move has a source. Do not mix the independent tool history into the receiver's history.
- The collection returns the original operation objects. It must not store another copy of the history.

**Common geometry interface**

```mermaid
classDiagram
    ShapeIR <|-- Shape2DIR
    ShapeIR <|-- Shape3DIR
    ShapeIR ..> OperationCollection : operations
    OperationCollection --> OperationIR : original operations
    OperationIR ..> OperandCollection : operands
```

**Shape2DIR and SketchIR**

```mermaid
classDiagram
    ShapeIR <|-- Shape2DIR
    Shape2DIR <|-- Entity2DIR
    Shape2DIR <|-- Boolean2DIR
    Shape2DIR <|-- Move2DIR
    OperationIR <|-- Boolean2DIR
    OperationIR <|-- MoveIR
    MoveIR <|-- Move2DIR
    Entity2DIR <|-- Circle2DIR
    Entity2DIR <|-- Rectangle2DIR
    Entity2DIR <|-- ContourIR
    SketchIR --> Shape2DIR : entities
    SketchIR --> SketchOperationIR : sketch operations
    OperationIR <|-- SketchOperationIR
```

**Shape3DIR and solid operations**

```mermaid
classDiagram
    direction TB
    ShapeIR <|-- Shape3DIR
    Shape3DIR --> "1" Shape3DOperationIR : producer
    Shape3DIR ..> ShapeOperationCollection : operations
    OperationCollection <|-- ShapeOperationCollection
    ShapeOperationCollection ..> Shape3DOperationIR : original operations
    OperationIR <|-- Shape3DOperationIR
    Shape3DOperationIR <|-- PrimitiveGeometryIR
    Shape3DOperationIR <|-- ExtrudeIR
    Shape3DOperationIR <|-- RevolveIR
    Shape3DOperationIR <|-- LoftIR
    Shape3DOperationIR <|-- BooleanIR
    Shape3DOperationIR <|-- SourceOperationIR
    SourceOperationIR <|-- DatumPreservingOperationIR
    DatumPreservingOperationIR <|-- Move3DIR
    OperationIR <|-- MoveIR
    MoveIR <|-- Move3DIR
    SourceOperationIR <|-- BodyCopyIR
    SourceOperationIR <|-- BodyPatternIR
    SourceOperationIR <|-- EdgeModifierIR
    SourceOperationIR --> Shape3DIR : source
    BooleanIR --> Shape3DIR : receiver and tool
    ExtrudeIR --> SketchIR : sketch source
    ExtrudeIR --> Shape2DIR : alternative profile
```

The solid diagram shows representative producers and transformations. The
complete implemented producer families are listed in
[Software Architecture — Operation families and application contract](../architecture/software-architecture.md#operation-families-and-application-contract).
The operation collection reads the original producer chain; it does not
store another copy of the operations.

SketchIR is a geometric construction source; it is not an assembly member.
ComponentIR belongs to the component and assembly model described in A03.14
and A09. A component owns completed solid roots, nested component definitions
and occurrence actions. It does not own SketchIR as an independent child.
Both domains may use OperationCollection without sharing a common owner
class or occupying the same place in the model.

Verify exact identity, operation order, independent Boolean tools and
open paths. The shared collection must not require another JSON history.

#### A03.08 — Calculate geometry properties in IR

The frontend creates and registers the IR operation. The IR calculates properties such as position, orientation and reference coordinates when requested. Preserve symbolic parameters and the original source objects. Do not change the stored history to calculate a property.

Review every existing position, datum and geometry calculation in the frontend and backend. Move CAD-independent calculations to their IR owner where needed. Keep actual CAD topology, measured properties, solver results and engine-specific decisions in the backend.

Use Shape2DIR.entity_geometry() to calculate a closed entity where supported.
Entity2DIR returns itself; Move2DIR calculates the displacement through
its source. Copy2DIR and Mirror2DIR use one reflection calculation in
ContourIR. Remove frontend coordinate reconstruction. A Boolean or open
path does not resolve to a single closed entity under the existing contract.
ExtrudeTranslator and other geometry consumers use the same evaluation.

The compiler collects and validates the original definitions. The backend
may create a primitive directly at its calculated final location. No
separate optimizer class or second model is required.

For reusable construction planes, preserve the individual owner-axis
move tuples in ConstructionPlaneIR, just as the current public
ConstructionPlane preserves them. Compute the origin in IR by adding
those tuples when a consumer requests it. Keep the existing ordered
rotation tuples. The two groups are independent: moves use owner axes
and rotations do not move the plane origin. The public value already
groups these calls; do not introduce a new Shape or a second frame
history to record their interleaving.

The frontend plane_intent function only converts the two groups to
typed scalars. Sketch, Revolve, reflection and the SolidCraft plane
translator continue to read the calculated origin and rotation basis.
Serialize the authored moves, not a second summed origin. The
SolidCraft owner-local plane cache keeps its existing equivalence rule
using the base, calculated origin and ordered rotations, so equivalent
literal move groups still share one CAD construction plane in the same
owner. Preserve parameter identities, mm/degree roles, saved edits and
existing sketch and reflection restrictions. Update the reusable plane
and positioned revolution example IR contracts and exercise multiple
moves in the existing shared-plane saved-edit test.

Verify original parameter, source and operation identities, evaluated
coordinates, named references and unchanged CAD command arguments.

#### A03.09 — Review all existing operation types

| Existing family | Required review |
| --- | --- |
| Planar primitives, contours, open paths and text | Original definitions, position, dimensions, names and parameter references. |
| Boolean2DIR, Move2DIR; contour copy and mirror | Exact operands and original operations; replace eager copy/reflection where necessary. |
| PrimitiveGeometryIR and concrete 3D primitives | Original geometry, creation, anchor and position. |
| ExtrudeIR, RevolveIR, LoftIR | Exact source geometry, sketch, axis and section references. |
| BooleanIR, JointCutIR, SplitIR and SplitSideIR | Receiver, independent tools, result identity and material restrictions. |
| Move3DIR, BodyRotateIR, ScaleIR, BodyMirrorIR, FeatureMirrorIR, BodyCopyIR, BodyRenameIR | Original source, transformation arguments, datum and copy boundaries. |
| AttachmentIR, AlignmentIR | Exact child and support references, placement and orientation. |
| BodyPatternIR | Original source and applied-operation references; preserve pattern quantity rules. |
| EdgeModifierIR, ShellIR, DraftIR, HoleIR, PlasticIR | Original receiver, selected features/references and operation arguments. |
| SheetBaseIR, SheetContourFlangeIR, SheetFoldIR, SheetEdgeFlangeIR, SheetHemIR, SheetPathFlangeIR, SheetPerforateIR | Original sources, receiver, sheet rules and reference identity. |
| RectangularPatternIR, CircularPatternIR, SketchMirrorIR | Sketch-owned associative operations and their local entity/operation references. |
| ConstructionPlaneIR, sketch dimensions and projections | Original support and parameter relationships; do not turn reference definitions into geometry operations. |
| OccurrenceIR, OccurrencePatternIR, PlacementIR, JointIR | Definition identity, exact target, ordered placement actions and both joint endpoints. |
| Configuration, parameter edits, material, appearance and drawing references | Preserve their existing metadata and exact target relationships. Do not classify all metadata as geometry operations. |

For each family record its public methods, IR type, owner, original operands, history access, any calculated properties, serialization, backend consumers and tests. Mark the existing behavior as correct or identify a concrete change. Include all existing variants and supported types; an operation that already meets the rule does not need to be rewritten.

##### Baseline operation assessment

The following findings identify the existing responsibilities and intended corrections. They are design inputs, not implementation status.

| Source inspected | Finding | Action |
| --- | --- | --- |
| `Shape2D.move`, `Shape2D._boolean` and `operations/profile.py` | Independent Move and Boolean already keep the original operands. A03.07 exposes the receiver's history and A03.08 calculates a moved entity in IR. | Retain; extend regression checks. |
| `Contour2D.copy`, `Contour2D.mirror`, `_reflect` | The frontend clones or reflects the contour, including a moved contour, instead of creating a Copy or Mirror operation. | A03.10: create explicit operations and move the geometry calculations into IR. |
| `Sketch._move`, `_append`, `_replace_entity`, `Shape2D.to_ir` and `SketchIR.entities` | Sketch movement replaces an entity with calculated geometry. Shape2D and Sketch also store the entity separately during construction. | A03.11/A05: keep the current expression and its own history; use one owner lookup. |
| `Shape3DIR.translated`, `positioned`, `rotated` | Composite/symbolic Move and Rotate retain their source. Literal primitive/attached Move replaces position; direct literal `at()` can also replace position. | A03.12: finish Move migration and determine how absolute placement should retain the authored operation. Do not equate `at()` with relative Move. |
| `Shape3D.scale`, `mirror`, `copy`, `rename` | Explicit ScaleIR, BodyMirrorIR/FeatureMirrorIR, BodyCopyIR and BodyRenameIR keep exact source or receiver references. Copy and whole-body mirror have independent history boundaries. | Retain existing histories; review consistent naming, metadata and backend evaluation. |
| `Shape3D.attach`, `on`, `align` and `PrimitivePlacementIR` | AttachmentIR and AlignmentIR retain exact child and support references. Their placement is calculated in IR. | Retain; verify subsequent moves and anchor handling. |
| `BooleanIR`, `JointCutIR`, `SplitIR`, `SplitSideIR` | Boolean distinguishes receiver and tool. JointCut has equal-status targets. Split uses a partition boundary and selected sides refer to the same producer. | Retain the distinct operand and result rules; do not merge tool history or invent a primary joint receiver. |
| `ExtrudeIR`, `RevolveIR`, `LoftIR` | Producers retain the original profiles, axis, ordered sections and extrusion start/termination references. | Retain; check creation and applied variants with existing tests. |
| `BodyPatternIR`, `FeatureMirrorIR` | Operations retain source, exact earlier applied operations and optional guide. | Retain feature versus whole-body history boundaries; review all pattern modes. |
| `EdgeModifierIR`, `ShellIR`, `DraftIR`, `HoleIR`, `PlasticIR` and sheet-metal producers | These use the existing solid operation and source contracts; selected edges/faces, guides and feature definitions are kept in the typed operation. | Review each variant's source, calculation and serialized fields; no replacement history needed. |
| `SketchOperationIR`, `SketchDimensionIR`, `SketchGeometricConstraintIR`, `SketchProjectionIR` | Sketch patterns and mirrors use local source addresses; dimensions, constraints and projections have their own typed operands. | A03.13/A07: keep sketch-level addresses independent of entity Move history. |
| `plane_intent` and `ConstructionPlaneIR` | The frontend adds the individual plane moves into one origin. Rotations remain ordered. The original displacement calls are not retained in the plane IR. | Review explicitly in A03.08/A03.09; a construction plane is a reference definition, not ShapeIR. No automatic new Shape subclass. |
| `ComponentIR.operations`, `OccurrenceIR`, `OccurrencePatternIR`, `PlacementIR`, `JointIR` | Component derives ordered actions from its stored objects; each action retains the exact source, target or joint endpoints. | Retain definition identity and assembly-level ordering. Review per-occurrence access and CAD-independent pose calculation in A03.14. |

Complete the method-to-IR inventory, including every public variant, its actual translator and required verification. Retain the existing implementation wherever it already meets the target contract.

##### Planar consumer impact

At design input revision `4daaa855`, independent Move is an operation while
a Move inside Sketch replaces a concrete entity. The following table defines
the affected consumers and their required target behavior.

| Public operation or consumer | Current source and contract | Required change or verification |
| --- | --- | --- |
| Shape2D.move outside Sketch; Boolean operators | `frontend/shapes/shape2d.py` creates Move2DIR or Boolean2DIR and registers the result. `ir/operations/profile.py` retains the exact source or receiver and tool. | Retain. Check operation identity, history order and parameter expressions in direct IR and standalone extrusion tests. |
| Contour2D.copy and mirror | `frontend/primitives2d/contour.py` reflects vertices, arc through points, position and any Move offsets using scalar expressions. Copy registers a separate root or appends a sketch entity; mirror replaces the current root or the same sketch entity index. | Move the existing coordinate calculation into IR in A03.08. A03.10 will replace the reconstructed source with explicit Copy2DIR and Mirror2DIR. Keep independent copy, names and the two supported mirror axes. |
| Shape2D.move inside Sketch | `Sketch._move` replaces a concrete Entity2DIR. `SketchIR.entities` accepts only concrete entities and serializes them directly. | A03.11 must store the current expression and preserve the original local index. Do not retain both a calculated entity and an expression in SketchIR. |
| Standalone extrusion | `ExtrudeTranslator._material` reads Boolean operands and calls `_entity`, which uses Shape2DIR.entity_geometry(). | Reuse that evaluation for Copy and Mirror; retain existing material and Boolean restrictions. |
| Sketch extrusion, Revolve and Loft | `SketchTranslator` dispatches directly on the concrete type of each entity. ExtrudeIR, RevolveIR and LoftIR also inspect individual entity types for restrictions. | Evaluate the entity for geometric type checks and CAD translation; retain the exact authored SketchIR and its source expressions. Preserve text restrictions and the extrusion taper and side-datum checks. |
| Associative sketch patterns | `PatternSourceIR.resolve` resolves the current entity or a preceding sketch operation. RectangularPatternIR validates the concrete circle source for suppression. | Preserve source addresses. Inspect the evaluated circle for the existing suppression restriction; do not make a Move or Copy an additional sketch-level pattern entry. |
| Named contour members and sketch references | `Contour2D._contour` follows Move2DIR to its source. `sketch_reference` binds by exact object identity; `resolve_sketch_reference` and `resolve_sketch_curve` inspect concrete geometry. | Separate exact owned-expression lookup from calculated geometry. Keep member indices and names, ownership rejection and independent-copy behavior. |
| Sketch relationships and SolidCraft binding | `SketchDimensionsIR.validate` reads concrete entities; SolidCraft `sketch_dimensions.py` uses concrete contours and their segments for curve counts and observed topology. | Keep relationship validation and member binding on the same evaluated geometry; retain symbolic coordinates and existing solver restrictions. |

Existing regression anchors: `test_contour_transformations.py`
(TEST-CMIRROR-OWNED-COPY, TEST-CMIRROR-STANDALONE, TEST-CMIRROR-INVALID-OWNER),
`test_parameter_sketch_move.py`, `test_sketch_patterns.py`,
`test_sketch_reference.py`, `test_sketch_dimensions.py`,
`test_sketch_dimension_binding.py` and `test_detached_multi_profile_cut.py`.

#### A03.10 — Planar geometry operations

Apply A03.07 and A03.08 to all supported planar operations, not just Move.

- Retain the original operands of Boolean2DIR. Keep open-path rejection and the restriction on Booleans inside a sketch.
- Use Move2DIR for relative moves without calculating new coordinates in the frontend.
- Add Mirror2DIR(source, axis) and Copy2DIR(source) for existing contour reflection and independent copy. Preserve vertex and segment names, symbolic coordinates and current capability limits.
- A copy refers to the source expression at the time of copying. Later changes to the original must not move the copy.
- Check every planar primitive and supported path type. A06 handles the later path-class consolidation; it must follow the same history rules.

Copy starts an independent operation history but retains the exact source
expression as an operand. Mirror continues that contour's history and
stores its axis. Neither operation calculates geometry when constructed.

Resolve named members from the original contour definition. Copy and
Mirror identify the new contour for ownership; Move preserves that
identity. Use the same lookup for Shape3D profile provenance, accepting
references from the transformed contour on its extrusion but rejecting
references from an independent copy. Preserve the existing direct named
Draft restriction for moved standalone profiles.

Use the same explicit operations inside and outside Sketch. Remove the
temporary reflection reconstruction path in A03.11. Verify source and
operation identity, independent copies, symbolic coordinates, arc
geometry, serialization, named selection and existing scope restrictions.
Frontend tests inspect authored IR; backend tests use direct IR inputs.

#### A03.11 — Sketch entity ownership

Introduce `entity_source`, `entity_geometry` and `entity_geometries` and
migrate geometry consumers before changing entity storage. SketchIR stores
Shape2DIR expressions that evaluate to one closed entity. Move, independent
contour Copy and in-place contour Mirror use the same classes inside and
outside Sketch. Remove the temporary contour reconstruction function.
Preserve existing entity and pattern source indices.

Migrate example IR contracts to record authored operations rather than
calculated coordinates, without changing example source or intended geometry.
Check explicitly authored zero-offset moves, symbolic slots, text, tube
construction, sketch references, associative patterns and Split source checks.
Keep existing measured geometry and coordinate assertions.

The baseline Sketch._move() calls Entity2DIR.translated() and replaces an entry in Sketch._entities with an entity at the calculated position. That representation does not retain individual moves.

Keep each entity's existing local index. The frontend creates an IR operation and updates that index to refer to the current expression. The expression retains its own history. SketchIR stores the current expressions and sketch-level relationships. It does not keep a second list of the individual entity operations or a separate collection of original primitives.

```python
with Sketch("Plate") as sketch:
    circle = Circle2D(d=20)
    circle.move(x=5)
    circle.move(y=3)
```

```mermaid
flowchart LR
    S["SketchIR.entities[0]"] --> M2["Move2DIR (0, 3)"]
    M2 --> M1["Move2DIR (5, 0)"]
    M1 --> C["Circle2DIR"]
```

The circle's history contains both Move objects; its calculated position is (5, 3) mm. In-place mirror retains its entity index. An independent copy receives a new entity index. Use the same IR calculations for standalone and sketch-owned geometry.

`entity_source(index)` returns the current expression; `entity_geometry(index)` calculates the positioned entity when needed. A05 removes duplicate frontend geometry storage. Reject absent, foreign or ambiguous sources.

##### Solid consumer impact

At design input revision `43bf82fa`, the public Move method chooses between
explicit Move3DIR and a replacement position based on the producer. This
loses the original primitive or relative placement object for literal
moves. The intended correction does not introduce a new CAD capability.

| Source and use | Existing behavior | Required change or verification |
| --- | --- | --- |
| Shape3D.move / Shape3DIR.translated / Move3DIR | Literal moves of direct primitives and AttachmentIR/AlignmentIR change the position field; symbolic and composite moves retain an operation. | Use one Move3DIR constructor for nonzero displacements. Keep zero relative displacement as a no-op. Retain the source and its name. |
| Shape3DIR.positioned / Shape3D.at | Direct literal placement may replace the initial position; other cases calculate a relative displacement from a chosen datum. | Review separately; a user-authored absolute placement is not a relative Move. Do not lose the absolute target or anchor. |
| Shape3DIR.literal_primitive_placement and primitive datum methods | A03.06 already reads the original analytic primitive and the accumulated literal displacement; orientation and center use this result. | Retain and test for Box, Cylinder, Cone, Sphere and Torus. A relative placement source has a different frame and must preserve its support and child. |
| SolidCraft ShapeTranslator._realize_geometry and _primitive_position | Literal analytic Move chains can emit a single primitive command if intermediate results are not needed. Direct AttachmentIR/AlignmentIR use the existing placement path. | Reuse the same eligibility for direct Boolean tools. Do not emit extra CAD Move or Combine commands solely because IR retains the source. |
| SolidCraft plan_boolean / _apply / additive pattern sources | Direct primitive operands are emitted into the target; a moved cylinder has a separate qualified symbolic path. Some eligibility checks inspect the immediate producer. | Preserve direct literal tool planning, feature spans and copy dependencies for retained Move chains. Keep the existing symbolic pattern restrictions. |
| Attachment and Alignment | Exact support and child references are already retained. Move3DIR rejects literal moves on these producers; frame methods currently inspect the immediate producer. | Admit the literal Move only with equivalent center, orientation, named datum and backend placement behavior. Preserve rejection of unsupported repeated placement and observed support cases. |
| Scale, Split, joint targets | Their existing checks already walk supported Move histories in several paths. | Retain restrictions and verify original source identity, output roles and command arguments; no new material capability. |
| Rotate, rename, copy, mirror, features and sheet metal | Explicit operation objects already keep exact typed sources. Material/appearance are result metadata. | Do not replace these operations. Review all direct consumers affected by the new primitive Move representation. |

Migrate the shared planning eligibility before public Move authoring.
The existing SolidCraft copy and feature dependency collection determines
whether a standalone primitive or direct Boolean tool can be created at
its calculated position without losing intermediate dependencies.

#### A03.12 — Solid geometry operations

Use Move3DIR for nonzero relative displacement of analytic primitives,
composites and Attach/Align results. Keep exact zero displacement as a
no-op under the existing solid contract. Preserve constructor anchors,
original source identity and body names.

Use Shape3DIR.literal_placement_source to calculate the position of a
direct primitive or an existing relative placement through literal
moves. Keep the primitive-only accessor's meaning. Reference.frame,
center, orientation, anchor selection and repeated-placement checks
must read the original Attach/Align operation. Reuse the calculation
for standalone and directly applied Boolean tools; do not use the
initial-creation shortcut for an attachment requiring observed support.

Preserve presentation and feature ownership for annotated initial
placements. A named creation feature remains on its original result.
A subsequent Move retains that result as its source; use the existing
ordered SolidCraft Move command when the earlier creation must remain
independently addressable. Verify that the feature handle and the
planned feature binding refer to the same original Box, and that later
moves do not acquire its name.

Remove the remaining position-replacement path for a literal initial
placement with material or appearance. Retain the exact source result
and the two independent annotation categories. The SolidCraft planner
reads the most recent explicit value of each category along that literal
translation chain, stopping at the original primitive or Attach/Align
result. It does not copy an annotation into a second editable IR field.
The existing initial-placement optimization may combine the commands
when the earlier result has no independent dependency. If a named
creation requires its own command, defer the assignment to the final
translated result; retain an earlier assignment when an independent
copy uses it. Track all contributing annotation identities in the
command plan and continue to reject annotated material tools and
unsupported symbolic or composite continuations.

Use the actual planned material assignments for preflight conflict
checks, together with the existing component material declarations.
A later explicit replacement must not create or validate an unused
earlier material definition. Verify exact sources, independent category
replacement, the same single primitive command for ordinary placements,
named creation followed by ordered translation, copy inheritance,
and the existing negative Boolean and symbolic cases. Measure the final
body's coordinates, material, mass and appearance in SolidCraft.
Keep absolute at() separate from relative Move; retain the absolute
target and anchor.

```mermaid
classDiagram
    DatumPreservingOperationIR <|-- Translation3DIR
    Translation3DIR <|-- Move3DIR
    Translation3DIR <|-- Position3DIR
    MoveIR <|-- Move3DIR
    Translation3DIR --> Shape3DIR : source
    Move3DIR : offset
    Position3DIR : target
    Position3DIR : anchor
    Translation3DIR : displacement()
```

Position3DIR stores the original source, absolute XYZ target and optional
bounds anchor. Shape3DIR.absolute_placement_coordinates resolves the
requested and current coordinates of the same datum. Translation3DIR
shares the source lineage, origin, scale pivot and datum calculation
between the relative and absolute operations. The two forms use the
same SolidCraft command planner and literal initial placement calculation.

First verify Position3DIR directly with existing neutral IR and the
shared command plan; then switch public at() and migrate its example
contracts. Preserve exact zero displacement as a no-op, symbolic
coordinates, constructor anchors, supported relative placements and
existing refusals for composite bounds anchors, Scale and Split.
The design of these two remaining cases must satisfy the same source
and ownership rules before their implementation is accepted.

Verify Box, Cylinder, Cone, Sphere and Torus with successive moves and
zero displacement, exact source and name. Verify original Attach/Align
support and child identity, center, orientation and named datums.
Compare standalone and applied command plans with equivalent baseline
placements. Check non-default grids, selected cut/join groups and feature
spans, copy dependencies, analytic and observed support, Split and Scale.
Keep existing symbolic restrictions. Migrate authored Move example IR
contracts, not unrelated nonzero positions.

Apply the reviewed rule to all solid operation families from A03.09. Finish the public primitive Move migration and retain Moves after Attach or Align. Keep an exact zero move as a no-op where the existing contract requires it.

Check rotation, scaling, absolute at(), mirror, copy, rename, Boolean tools, features, patterns, holes, sheet metal, Split and joint results. Retain anchors, datums, parameter expressions, exact receivers, feature naming, material and appearance. Preserve each supported operation's existing result and restriction rules.

Reuse the existing Shape3DIR operation collection. Do not replace working solid operations simply to make their classes look like the planar classes. Update only the differences identified in A03.09.

#### A03.13 — Sketch operations and relationships

SketchIR.operations contains operations that belong to the sketch, such as associative patterns and mirrors. The individual Move, Mirror or Copy history of an entity belongs to that entity.

A sketch pattern references the current source entity by its stable local index, or an earlier sketch-level operation. Moving the source later must update the associated pattern as today. Retain constraints, dimensions and projections with their actual owners. Do not insert entity Move operations into the pattern index or keep a second copy of the entity history.

#### A03.14 — Component and occurrence operations

**Component and assembly structure**

```mermaid
classDiagram
    ModelIR --> ComponentIR : root component
    ComponentIR --> Shape3DIR : solid roots
    ComponentIR --> ComponentIR : nested definitions
    ComponentIR --> OccurrenceOperationIR : ordered actions
    OperationIR <|-- OccurrenceOperationIR
    OccurrenceOperationIR <|-- OccurrenceIR
    OccurrenceOperationIR <|-- OccurrencePatternIR
    OccurrenceOperationIR <|-- PlacementIR
    OccurrenceOperationIR <|-- JointIR
    OccurrenceIR --> ComponentIR : direct source
    OccurrenceIR --> OccurrenceIR : linked source
```

This diagram shows the existing assembly model, separate from the
geometry diagrams in A03.07.

Review ComponentIR.operations, OccurrenceIR, OccurrencePatternIR, PlacementIR and JointIR against the same ownership rule. A placement must refer to the exact component or occurrence it moves. A joint keeps both endpoints. A component definition is not copied when an occurrence moves.

Preserve ordered occurrence actions and exact target identity. Keep assembly-level ordering where required by the existing behavior. Do not impose a ShapeIR history or a geometry transformation on a component. Reuse existing collections where they already meet the rule.

**Relative occurrence placement.** Today `_relative_place` calls
`resolve_relative` and stores both the authored datum references and their
calculated absolute position in PlacementIR. The owner validator calculates
the same position again to check that stored snapshot. Keep the references,
not the snapshot. PlacementIR stores XYZ (and optional rotation for at) for
move, rotate and at. For align and on it stores the existing RelativePlacementIR
payload, with exact support/child paths and the authored surface offset.
The operation name is align or on, not at. No XYZ or rotation is stored or
serialized for these relative actions; reject attempts to supply both forms.
The target and the relative child root must be the same object.

The existing OwnerPoses evaluator folds the ordered owner objects. A relative
action resolves its own pose using the current preceding state, preserving
symbolic coordinates, child orientation and the copy-time position of linked
occurrences. Reuse the existing geometric calculation in assembly_placement.py.
The frontend validates the requested action before registration using this
same evaluator; the IR validates direct construction against the preceding
owner objects. Remove validate_relative_snapshot: there is no second pose to
compare. Component and occurrence definitions and all public method signatures
stay unchanged.

| Consumer | Intended change |
| --- | --- |
| PlacementIR, Pose.apply and OwnerPoses | Evaluate absolute actions from authored coordinates and relative actions from their references. Retain the single ordered owner collection. |
| Frontend _relative_place | Register the authored action after IR validation, rather than a calculated at action. |
| plan_assembly / SolidCraft assembly executor | Retain the existing planned pose and use its symbolic position for both capability checks and placement commands. Preserve the first-editable-placement, copy and joint restrictions. |
| ModelIR parameter collection and owner_dict | Read the existing authored references and offset. Relative JSON retains the relative payload and correct operation name, without derived XYZ/rotation. |
| Existing relative snapshot, assembly, placement and instance tests; assembly_alignment example | Verify the same exact copy-time support, symbolic declaration, geometry, invalid references, independent instances and evaluated pose. Reject stored relative coordinates or rotation at construction. Keep existing SolidCraft geometry and save/reopen checks. |


#### A03.15 — IR serialization and consumers

Review the JSON representation of every affected type, not just Move. Retain existing fields and tags when their meaning is unchanged; migrate names that no longer match their concrete types. Serialize the original operands and operations without a duplicate editable history or calculated geometry. Use move2d, move3d, mirror2d and copy2d as applicable. Define any necessary owner-local JSON references together with A07; do not introduce a general graph serialization format without a concrete requirement.

Update affected inspection metadata, examples, parameters, references, profile selection, compiler and CAD translators as each operation family changes.

#### A03.16 — Verify all operation families

For every family in A03.09, identify an existing test or add a new one. Check the original operation and operand identities, operation order, parameter expressions, ownership boundaries, serialization and calculated geometry. Verify that the frontend does not discard an authored operation.

Use the same geometry and supported-operation regression tests before and after the change. Compare command arguments, measured bounds and volume, feature and reference identity, parameter edits and save/reopen results. Check associative patterns before and after changing their source, independent copies and mirrors, Attach/Align and component placement.

Retain the existing tests in test_parameter_sketch_move.py, test_sketch_patterns.py (TEST-SKPAT-CHAIN-SOURCE), test_placement.py, test_split_roles_authoring.py and test_contour_transformations.py (TEST-CMIRROR-OWNED-COPY, TEST-CMIRROR-STANDALONE). Update old flattened-IR assertions without removing geometry or parameter checks. The remaining test references for paths, solid operations, assemblies and backend execution are in A06–A10.

### A04 — Builder and primitive creation

| Step | Proposed change |
| --- | --- |
| A04.01 | Move typed primitive argument conversion and IR construction to frontend/construction/primitives2d.py and primitives3d.py where needed. Reuse dimension_value, round_dimension and existing validation. |
| A04.02 | Keep public primitive signatures. Constructors use the prepared IR without storing duplicate dimensions. Tube and TaperedBox use the same sketch and solid construction functions as user models. |
| A04.03 | Review the final location of create_solid() and _commit_application() together. Keep one result allocation and registration path; reuse prepare_capture, atomic_registration and owner tracking. Do not restore creation.py as a forwarding module. |
| A04.04 | Public operation methods call typed construction functions. The result is the registered frontend handle, not a second model object. Use deferred imports only where needed to prevent initialization cycles. |

Do not add a public Builder API or one class containing every CAD operation. SketchBuilder and PathBuilder hold temporary state; ordinary constructors do not need a builder object.

**Construction ownership.** The analytic primitive constructors currently
convert public Scalar arguments and instantiate IR directly. Keep each public
class and signature; move the conversions and typed IR creation to the two
construction modules. They return only IR and never register a frontend
object. Share the existing XY point conversion within the straight and curved
slot constructors. Text retains its active-Sketch check at its public entry.
Path construction remains in A06. Tube and TaperedBox continue to compose the
same public primitives, Sketch, extrude and shell; do not introduce a second
implementation for these combinations.

Shape3D currently has two registration paths: its constructor calls
capture_feature then register, while _commit_application prepares feature
capture and commits the owner transaction. Use _commit_application for both,
accepting the already allocated public primitive as the final result when
called from its constructor. All other results are allocated by the same
commit function. Prepare the capture before mutating the root registry;
on failure restore the existing owner records and the feature reference.
Remove capture_feature if it has no remaining consumer. Keep create_solid
with the solid commit function; do not create a forwarding module.
Verify the public primitive's exact class and IR, one root per successful
constructor, a failed registration after an actual root write, and recovery
inside the same named Feature. Retain the existing application rollback test.


**Verification:** test_profiles.py, test_planar_primitives.py, test_extrude.py, test_component_authoring.py and test_split_authoring.py. Verify one registered root on success, none on failure, and unchanged feature capture and root ownership after rollback.

### A05 — Sketch construction

| Step | Proposed change |
| --- | --- |
| A05.01 | Move Sketch into frontend/sketches/sketch.py. Keep its public workplane arguments, context manager, chain/pattern methods and solid operation methods. |
| A05.02 | Add SketchBuilder in construction/sketch.py. While the context is open, it stores the workplane, current entity IR references, sketch-level operations and unfinished path if present. Provide append_entity(), resolve_entity(), append_operation() and finish(). |
| A05.03 | Independent Shape2D holds its IR. A sketch-owned Shape2D holds only the owner and entity index. Contour2D and named references use the same lookup for vertices, segments, copy, mirror and move. |
| A05.04 | Move active sketch ContextVar and token handling to construction/sketch.py. Primitive constructors and Component query the same active scope through an accessor. |
| A05.05 | On successful exit, finish SketchIR and register it in one transaction. Release the temporary builder. If validation or registration fails, leave the handle incomplete, keep the previous model unchanged and restore the context. |

A sketch context remains single-use and cannot nest. A completed entity handle resolves the current expression at its original index; a read must not create another root. Keep the existing workplane and related-sketch restrictions.

**Construction lifetime and dependencies.** Sketch currently holds the
workplane, mutable entity list, pattern list, chain handle and ContextVar
token. Shape2D and Contour2D also keep a separate current entity reference.
Move the temporary fields and active scope into SketchBuilder. The public
Sketch retains only its temporary builder and completed SketchIR. Keep the
existing chain and pattern handles in the relocated Sketch module until
A06 and A07; do not introduce new path or selection semantics here.

```mermaid
flowchart TD
    E["Enter Sketch"] --> B["Activate builder for exact Sketch owner"]
    B --> A["Append typed entity; return stable index"]
    A --> M["Move / mirror updates the same index; copy appends"]
    M --> F["Finish SketchIR"]
    F --> R["Register Sketch in owner transaction"]
    R --> S["Release builder; restore active scope"]
    B -. "Exception / incomplete chain" .-> X["No completed IR or root"]
    F -. "Validation or registration failure" .-> X
    R -. "Rollback" .-> X
    X --> S
```

Construction code imports the public Sketch and SketchChain types only
under TYPE_CHECKING. Shape2D and Contour2D use the single scope accessor
and owner lookup. An independent Shape2D stores its own IR; a sketch-owned
handle stores the owner and entity index, not an additional IR reference.
During construction, named contour reads resolve the current entity in
the builder. After successful exit they resolve the same index in the
completed SketchIR. Public to_ir() on an owned handle still requires a
completed sketch. Editing requires the exact active owner. The compiler,
Loft, component scope checks, sheet-metal methods and public exports use
the actual relocated class or scope accessor; remove frontend/sketch.py
without a forwarding module.

Test the existing move, independent copy, mirror and reference identity
cases before and after the context closes. Inject a registration failure
after the root has been written, confirm that the original model and
active scope are restored, and reject reads of the failed sketch.


**Verification:** test_sketch_context.py (entity collection, context restoration, invalid entity); test_contour_transformations.py (owned copy and invalid owner); test_parameter_sketch_move.py. Add a forced registration failure and identity checks before and after completion. Check that the duplicate frontend geometry fields are gone.

### A06 — Paths

| Step | Proposed change |
| --- | --- |
| A06.01 | Replace ContourIR and OpenChainIR with PathIR(vertices, segments, position, closed). Closed paths keep named vertices, corner radii and line/three-point arcs. Open paths keep unnamed vertices where applicable and their supported tangent arcs. |
| A06.02 | Replace ContourVertexIR with PathVertexIR(point, name, radius). Keep generated fillet names and current name requirements. |
| A06.03 | Use PathBuilder for declarative Path2D and incremental Sketch.chain()/line() construction. Replace SketchChain while retaining line_to(), tangent_arc_to() and finish(). |
| A06.04 | Replace OpenSketchChain with a completed Path2D bound to the exact sketch and entity index. Keep contour_flange() as a delegating method. Remove Contour2D; move its supported vertex, segment, mirror and copy methods to Path2D. Polygon2D uses the same path construction. |
| A06.05 | Store an open path in the sketch entity collection. Derive the open_path role rather than keep a separate open_chain definition. Update references, dimensions, translation, Fold, Path Flange and Contour Flange. |

```mermaid
classDiagram
    Shape2D <|-- Path2D
    Path2D <|-- Polygon2D
    Path2D --> PathIR
    PathBuilder --> PathIR : finishes
    Entity2DIR <|-- PathIR
    PathIR *-- PathVertexIR
    PathIR *-- LineSegmentIR
    PathIR *-- ArcThroughSegmentIR
    PathIR *-- TangentArcSegmentIR
```

A closed path has as many segments as vertices; an open path has one more vertex than segment. Preserve connectivity, symbolic endpoint equality, permitted corner radii, tangent-arc predecessor rules and zero-length rejection. Public Path2D(elements) still requires Close. Do not enable standalone open paths or mixed open/closed sketches. An open path is not a closed extrusion profile.

Keep the existing `contour` and `open_chain` JSON tags as connectivity descriptions of one PathIR. Serialize each path exactly once, in SketchIR.entities; remove the separate sketch open_chain field. Closed paths retain the existing named-vertex format. Open paths retain their point list format (derived from the vertices), without inventing public vertex names or a second set of coordinates. Open sketch references and related-seed addresses use entity index 0 rather than the previous None sentinel; update the affected direct-IR cases and example contracts. No change to public line(), chain(), finish(), contour_flange(), fold() or path_flange() call syntax.

Implementation boundaries:

- PathIR owns one ordered vertex tuple, one segment tuple, one position and a boolean closed. PathVertexIR permits unnamed vertices for open connectivity; retain the existing absence of open-vertex names and radii. PathIR validates segment cardinality and endpoint connectivity once, retaining the existing closed-only radii and open-only tangent-arc conditions. Closed paths support symbolic translation, copy and mirror as before; open paths remain unmoved and cannot become material operands or pattern sources.
- SketchBuilder registers a completed open path into the same local entity list as other geometry, and never registers an unfinished path. SketchIR.open_path is a derived role, not an additional field. Preserve the existing single-open-path/standard-plane restrictions, and reject open three-point arcs without related seeds.
- Sketch reference and dimension resolution must use the same local entity index and member connectivity. Closed endpoints wrap; open endpoints do not. Related seed enumeration and CAD binding must visit the open path once.
- SolidCraft uses one PathIR translator, with closed/open command branches. Keep the existing command order, curve IDs and arc/fillet behavior. The sketch and sheet-metal executors derive whether zero or one native profile is required from the open_path role. Fold and path-flange retain their existing curve-type restrictions.
- Migrate the actual API concept/binding declarations and all direct-IR tests together with the frontend type change. Delete replaced modules and identifiers rather than leave forwarding classes or aliases.

**Verification:** test_path.py (equivalent absolute/relative/polygon paths and symbolic closure); test_sketch_reference.py; test_sketch_dimensions.py; test_sheet_metal_frontend.py (open chain, owned chain consumption, arc rejection). Check exact path identity and that unfinished paths do not register roots.

### A07 — Patterns and references

| Step | Proposed change |
| --- | --- |
| A07.01 | Replace PatternSourceIR(index, pattern) with LocalSourceIR(kind, index). Kind is entity or operation. Resolve entity references by local index and operation references in the ordered sketch-level collection. Do not include an entity's own history in that index. Reject foreign, out-of-range and forward operation references. |
| A07.02 | Replace SketchPattern with OperationReference(owner, index). A mirror can return this handle. select()/exclude() apply only to a selectable grid. |
| A07.03 | Rename SketchProfileSelection to ProfileSelection. Keep the owner and the typed PointProfileSelectionIR or PatternProfileSelectionIR, not copied geometry. Pattern selection uses the index in SketchIR.operations. |
| A07.04 | Keep Feature as a named solid operation reference and OccurrencePattern as the result of linked occurrence placement. They have different purposes; no common frontend reference base is required. |
| A07.05 | Share rectangular_inputs, pattern_quantities and scalar conversion. Move sketch pattern construction to operations/pattern.py. Keep the domain-specific result types. |

Preserve original-inclusive count, independent spacing/extent modes, signed spacing, suppression, complement selection and parameter identity. A backend derives command indices from the same ordered collection.

**Verification:** test_sketch_patterns.py, test_sketch_pattern_validation.py, test_profile_selection.py, test_generic_pattern_source.py, test_occurrence_pattern.py and test_pattern_quantities.py. Check that an entity Move does not change sketch-level pattern indices. Retain rejection of invalid selection references.

### A08 — Solid operations

Move argument conversion and IR construction out of public methods into the existing or proposed typed operation functions. Keep the method names and signatures. Keep neutral validation in IR and CAD capability checks in the backend.

| Step | Operations | Proposed construction module |
| --- | --- | --- |
| A08.01 | Shape2D.extrude(), Sketch.extrude() | operations/extrusion.py; share extent and selection handling while retaining the existing accepted arguments. |
| A08.02 | Revolve, Loft | operations/revolve.py and loft.py; retain source, axis and section order. |
| A08.03 | Sheet metal creation, contour flange, fold, flange, hem, path flange and perforate | operations/sheet_metal.py; share sheet rule conversion and receiver validation. |
| A08.04 | Join, cut, intersect, holes, plastic features and joint cut | operations/application.py; retain exact Operand, Application and prepared results. |
| A08.05 | Move, rotate, scale, mirror, copy, at, attach, align and on | operations/transforms.py; use A03 geometry and reference rules. |
| A08.06 | Linear, rectangular, circular and path patterns | operations/pattern.py; use A07 inputs and source selection. |
| A08.07 | Fillet, chamfer, draft, shell and split | operations/modifiers.py; keep Split side identity and current-root activation. |
| A08.08 | Configuration, parameter edits, feature suppression, naming, material and appearance | Keep existing typed metadata owners. |

All solid construction uses the result commit selected in A04. Remove the replaced construction code rather than keep duplicate functions. No generic operation dictionaries are required.

**Verification:** test_extrude.py, test_revolve.py, test_loft.py, test_sheet_metal_frontend.py, test_recursive_feature_composition.py, test_split_authoring.py and test_surface_placement.py. For each family, retain operand identity, invalid-owner checks, rollback, CAD command and measured geometry tests.

### A09 — Components and occurrences

| Step | Proposed change |
| --- | --- |
| A09.01 | Move component definition construction to construction/component.py. Reuse collect_component() and the existing scope. Finish ComponentIR from the original registered definitions and actions. |
| A09.02 | Release temporary root collection after successful completion. Keep typed configuration, parameter edits, anchors and presentation data in the completed model. |
| A09.03 | Use the same construction functions for Occurrence, copy and instance. Reuse the owner-local definition cache; do not clone a component definition for every occurrence. |
| A09.04 | Keep _Placement as the shared implementation for Component and Occurrence. Delegate to typed placement and joint functions. PlacementIR retains ordered actions and the exact target; JointIR retains both endpoints. |
| A09.05 | Preserve named Assembly definitions, unnamed sibling selection and occurrence pattern restrictions. An unnamed sum is not another physical occurrence. |

Component and Occurrence are not Shape subclasses. A failed component or instance operation must not leave a completed definition, cached instance or registered root.

**Verification:** test_component_authoring.py, test_component_instances.py, test_placement.py, test_occurrence_pattern.py and test_nested_components.py. Retain pose, linked definition, rollback, joint endpoint and actual CAD geometry tests.

### A10 — Compiler and backend

| Step | Proposed change |
| --- | --- |
| A10.01 | Compiler uses Shape for general geometry and Shape3D for solid-only checks. Collect existing completed IR objects in ModelIR without rebuilding them. |
| A10.02 | Update ModelIR and ComponentIR validation and serialization for A02, A03 and A06. Keep parameter, drawing, configuration and exact result references. |
| A10.03 | Keep Backend.execute(model: ModelIR) -> Design. No dependency on frontend classes or builders. Standalone planar roots remain unsupported where they are unsupported today. |
| A10.04 | SketchTranslator and SketchExecutor use the ordered sketch operations and common path definition. Extrude and section/sheet translators accept only their currently supported sources. |
| A10.05 | ShapeTranslator and SolidExecutor use Shape3DIR and Move3DIR. Keep material plan, ResultKey, result ledger, feature identity and Split side identity. |
| A10.06 | AssemblyExecutor uses the existing component definitions and placement actions. Keep physical occurrence behavior. |
| A10.07 | Remove retired modules, classes and imports. Compare direct IR and public authoring results, CAD command arguments, measured geometry, parameter values and save/reopen behavior. |

Update affected consumers in the step that changes the IR; do not defer necessary fixes until A10.

**Verification:** architecture dependency tests; test_detached_multi_profile_cut.py, test_sketch_dimension_binding.py, test_sketch_grid_binding.py, test_split_roles_contract.py and test_occurrence_pattern_binding.py. Retain the existing extrusion, Revolve, Loft, sketch pattern, sheet metal and assembly integration tests. Add an exact-object identity test from frontend through ModelIR.

## 5. Release verification

The following evidence is required before acceptance:

| Area | Required evidence |
| --- | --- |
| Software | All relevant lint, format, typing, architecture, unit, API and module checks on the final implementation. |
| Integration | Source integration and example IR checks; retired imports and identifiers absent from active consumers. |
| CAD | Existing SolidCraft regression cases, including measured bounds/volume, feature and reference identity, parameter edits and save/reopen. |
| Ownership | Exact frontend-to-IR identity, one sketch history, correct component roots and rollback. |
| Documentation | Architecture document matches implemented code; current API and browser checks pass. |
| External consumers | Check the catalog, tooling and external imports or changed JSON consumers before release. |
| Permanent verification | Ready/permanent qualification and DEV integration according to the existing process. |

A03 and the local reference part of A07 must agree before sketch-level operation references are migrated. A04/A05 share the result and sketch construction rules. A06 changes both the path representation and its consumers. A10 verifies the completed work; it does not postpone required fixes from earlier steps. Record actual verification and deviations in PR #1133; write the final review only after acceptance.

Historical snapshots and accepted change records remain unchanged. The current IR has one representation for each definition. Preserve unaffected JSON fields and migrate changed names, references and tests together.

## 6. Baseline import review

At the baseline revision, 27 of 28 candidate product modules contained an import of the former geometry or sketch classes. The table records the original files and the required type or service. It is not a list of current file paths and does not establish that all tests, API metadata or external consumers have been migrated.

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

The [software architecture](../architecture/software-architecture.md) describes the implementation. Update it with each implemented step; do not present proposed classes as existing code.
