# Change 0455 — Shape, Sketch and model construction

**Status:** A01 and A02 implemented; A03 in progress; A04–A10 proposed. Permanent verification and DEV integration remain open.  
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

## 2. Implementation status

| Step | Scope | Status |
| --- | --- | --- |
| [A01](#a01--frontend-shape-classes) | Frontend classes and API names | Implemented; Draft software, module and browser checks passed |
| [A02](#a02--ir-geometry-classes) | IR geometry and operation classes | Implemented; Draft software checks passed |
| [A03](#a03--operation-ownership-history-and-ir-evaluation) | Operation ownership, history and IR evaluation across all types | In progress; A03.01–A03.07 passed Draft software checks |
| [A04](#a04--builder-and-primitive-creation) | Primitive construction and result registration | Proposed |
| [A05](#a05--sketch-construction) | Sketch construction and ownership | Proposed |
| [A06](#a06--paths) | Open and closed paths | Proposed |
| [A07](#a07--patterns-and-references) | Patterns and local references | Proposed |
| [A08](#a08--solid-operations) | Solid operation functions | Proposed |
| [A09](#a09--components-and-occurrences) | Component construction and placement | Proposed |
| [A10](#a10--compiler-and-backend) | Compiler, backend and final verification | Proposed |

A01 and A02 have passed focused software verification. A03 is not complete. A green documentation-only run is not evidence that changed software passed. No permanent qualification or DEV merge is recorded for Change 0455.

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

**Status:** implemented; focused software, module and browser checks passed.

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

#### A01.04 — Verification results

| Check | Result | Evidence |
| --- | --- | --- |
| Software | 12 architecture tests; 2,712 unit tests; 35.8 s | [50517913638](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50517913638) |
| Module tests | 8 modules passed | [50518042911](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50518042911) |
| Website and Chromium | Passed after correcting the browser route | [50526515009](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50526515009) |

Implementation and corrections:

- Frontend class changes: `073f838f`. Removed imports and dependency inventory entries were corrected after [50487520675](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520675), [50501316663](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50501316663) and [50507551388](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50507551388).
- API migration: [b5fbb245](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/b5fbb24592be3f2101e91157d0feae553e12ebe5). Three JSON-formatted API files still contained old IDs; corrected in `b0ed8a31`.
- Browser preview [50518045156](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50518045156) failed because the test requested the removed Body route. Commit `4b556729` corrected the URL and checks the HTTP response before inspecting the page. The next preview passed.
- Change 0456 was integrated separately through PR #1135 at DEV `44d1f9093d6591bb5ed4a2baac517a849f0960ec`; the changes did not overlap.

Keep the existing hierarchy, compiler, Component, Split and atomic registration tests. No change to model geometry is intended in A01. External catalog consumers and permanent verification remain open.

### A02 — IR geometry classes

**Status:** implemented; focused software checks passed.

#### A02.01 — Geometry class names

| Previous class | Implemented class | Purpose |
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

#### A02.04 — Verification results

| Check | Result | Evidence |
| --- | --- | --- |
| Operation class migration | 11 architecture tests; 2,710 unit tests; 31.7 s | [50510155022](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50510155022) |
| Geometry and API contracts | 12 architecture tests; 2,712 unit tests; 31.9 s | [50512213135](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50512213135) |

Operation contracts: `d969979e`. Geometry hierarchy and ownership: `3e6c5cdd`, `a923653e`. API concept inventory and architecture document: `fa36c555`.

An A01 definition-order error was corrected in `1a540460`. The API concept inventory was also corrected to match the new exports.

The tests cover class inheritance, closed/open profiles, original operand identity, ordered solid operations and retired class names. A02 requires no new CAD operation. Permanent verification remains open.

### A03 — Operation ownership, history and IR evaluation

**Status:** A03.01–A03.07 implemented and software tested. A03.08 in progress; A03.09–A03.16 remain open. The earlier completed checkpoints retain their original scope and evidence.

#### A03.01 — Remove AuthoredOriginIR

**Status:** Draft software checks passed.

Move `origin_coordinates()` to Shape3DOperationIR. If the operation supplies no origin, Shape3DIR uses its own position.

SourceOperationIR obtains its origin from the source shape. BooleanIR, ScaleIR and PrimitivePlacementIR keep their existing origin calculations. Remove the old AuthoredOriginIR type check.

#### A03.02 — Rename RigidDatumOperationIR

**Status:** Draft software checks passed.

Rename RigidDatumOperationIR to DatumPreservingOperationIR. The class keeps a geometric reference associated with its source object.

- Move translates the reference point.
- Rotate rotates the point and its coordinate system.
- Rename leaves the point and coordinate system unchanged.

Retain SourceOperationIR and the existing rules for supported datums and restricted material results.

A03.01 and A03.02: [commit 35e37d82](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/35e37d82b29b72e4137cd21600edbe80678efb0c). [Draft 50515141917](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50515141917) passed in 26.1 s: 12 architecture tests and 2,712 unit tests.

#### A03.03 — Common MoveIR class

**Status:** Draft software checks passed.

Add MoveIR with the original source and displacement. It implements OperationIR. Keep XY and XYZ validation in the respective concrete classes.

#### A03.04 — Move2DIR and Move3DIR

**Status:** Draft software checks passed.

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

Implementation: [2cfb15ed](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/2cfb15ed871194db845d804da1b64e0dd127d41d).

#### A03.05 — JSON and API inspection names

**Status:** Draft software checks passed.

| Old JSON type | New JSON type |
| --- | --- |
| profile_move | move2d |
| body_move | move3d |

Update expected example IR, API evidence and test assertions. Do not emit both names or introduce compatibility aliases. Check A01 and A02 as well: frontend classes and abstract IR bases do not require new JSON objects. Solid inspection references use Shape3DIR.

A03.03–A03.05: [Draft 50517529545](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50517529545) passed in 42.3 s (12 architecture tests, 2,712 unit tests). Earlier runs found old imports in unit tests and formatting errors; these were corrected. The architecture test now rejects retired class names in both product code and unit tests. Run 50517218291 was documentation-only and did not verify the software.

#### A03.06 — Retain literal primitive moves in IR

**Status:** Draft software checks passed; public Move migration is separate.

Allow explicit Move3DIR objects to refer to an analytic primitive, for example a Box. Keep the original primitive, anchor and each nonzero displacement.

```mermaid
flowchart LR
    A["BoxIR"] --> B["Move3DIR: X +4 mm"]
    B --> C["Move3DIR: Y -2 mm, Z +5 mm"]
```

The IR can calculate the final primitive position from these objects. SolidCraft can create the Box directly at that position when no intermediate result or metadata requires a separate CAD operation. The original IR still contains both moves. Keep ordered native moves when the intermediate result is needed.

Implemented in [02abdc36](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/02abdc364cd01f0439a373ca564a017e48fd49a4). New tests check the original Box and Move objects, anchors, cardinal reference points and the single Box creation command. The existing test that rejected explicit literal primitive moves was updated to check the new contract.

[Draft 50527457540](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50527457540) passed in 28.4 s: 12 architecture tests and 2,714 unit tests. No actual CAD model was built in this Draft.

#### A03.07 — Operation history belongs to the object

**Status:** implemented for the current Shape2DIR and Shape3DIR classes; Draft software checks passed.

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

Implementation: [8cb7c3ef](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/8cb7c3ef80f2375c7e84da97c591c80349977b8b). ShapeIR declares operations. Shape2DIR reads its existing expression history, following the original Move source or Boolean receiver. Shape3DIR retains its existing collection. Two new direct IR tests check exact identity, operation order, independent Boolean tools and open paths. No geometry or JSON format changes were needed. The first run failed the public/private method ordering check; the helper placement was corrected.

[Draft 50532190412](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50532190412) passed in 40.5 s: 12 architecture tests and 2,716 unit tests.

#### A03.08 — Calculate geometry properties in IR

**Status:** in progress; the first planar evaluation change passed Draft software verification.

The frontend creates and registers the IR operation. The IR calculates properties such as position, orientation and reference coordinates when requested. Preserve symbolic parameters and the original source objects. Do not change the stored history to calculate a property.

Review every existing position, datum and geometry calculation in the frontend and backend. Move CAD-independent calculations to their IR owner where needed. Keep actual CAD topology, measured properties, solver results and engine-specific decisions in the backend.

First implementation: Shape2DIR.entity_geometry() returns a calculated closed entity where supported. Entity2DIR returns itself; Move2DIR calculates the displaced entity through its source. ExtrudeTranslator now uses this calculation rather than handling Move2DIR itself. A Boolean or open path does not resolve to a single closed entity under the current contract. Tests check the original parameter, source and operation identities. Sketch-owned authoring and the remaining evaluation review are still open.

Implementation: [61bfa25a](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/61bfa25ab4b6e82dd00479e5a2b5b744c7d4389e). [Draft 50532526682](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50532526682) passed in 42.3 s (12 architecture tests and 2,718 unit tests). The preceding run found an import formatting error, corrected in `9c593539`. Existing extrusion planning tests pass; no actual CAD execution was performed.

The compiler collects and validates the original definitions. The backend may use the calculated position to create a primitive directly at its final location. No separate optimizer class or second model is required.

#### A03.09 — Review all existing operation types

**Status:** in progress. The current IR classes and their operand contracts have been inspected. The method, serialization, consumer and test review is not complete.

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

##### First source review

The following findings describe the current code, not completed CAD verification.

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

Next complete the method-to-IR inventory, including every public variant, its actual translator and verification references. The initial inspection is not evidence that every operation already complies.

##### Planar consumer review

Reviewed source revision `4daaa855`. The current planar authoring and backend
paths use two different representations. Independent Move is an operation;
a Move inside Sketch currently replaces a concrete entity.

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
These tests have not been rerun for this review.

**Next implementation checkpoint (A03.08):** relocate the current contour
reflection calculation from the frontend to `ir/operations/profile.py`.
Both contour copy and mirror will use that single function. Keep the existing
input, result, scalar and registration contracts for this checkpoint; no JSON
change is intended. This removes coordinate calculation from the frontend
without changing sketch storage before its consumers are migrated. The
calculation remains temporary in its current form: A03.10 must retain the
original expression as an operand of Copy2DIR or Mirror2DIR instead of
storing the reconstructed expression as the authored result. Verify the
existing contour tests and add direct IR evaluation coverage.

#### A03.10 — Planar geometry operations

**Status:** direct IR software checks passed; standalone and sketch-owned contour migration implemented; Draft software checks passed.

Apply A03.07 and A03.08 to all supported planar operations, not just Move.

- Retain the original operands of Boolean2DIR. Keep open-path rejection and the restriction on Booleans inside a sketch.
- Use Move2DIR for relative moves without calculating new coordinates in the frontend.
- Add Mirror2DIR(source, axis) and Copy2DIR(source) for existing contour reflection and independent copy. Preserve vertex and segment names, symbolic coordinates and current capability limits.
- A copy refers to the source expression at the time of copying. Later changes to the original must not move the copy.
- Check every planar primitive and supported path type. A06 handles the later path-class consolidation; it must follow the same history rules.

The first implementation adds Copy2DIR and Mirror2DIR for the existing closed
contour scope. Copy starts an independent operation history but keeps the
exact source expression as an operand. Mirror continues that contour's
history; its axis is stored explicitly. Neither calculates geometry when
constructed. ContourIR owns the shared reflection calculation used by these
operations and the temporary existing frontend path. Direct IR tests check
source identity, independent history, symbolic coordinates, arc geometry,
serialization and the existing scope restrictions.

The frontend continues to use the previous representation until the sketch
entity collection and named reference consumers can accept the new
expressions. In particular, a calculated contour returned for inspection
must not replace the exact authored reference owner. No public method has
been added or changed. Draft 50534150424 stopped at formatting before
typing and unit tests; the affected formatting is corrected in this
implementation. The next software run must verify both checkpoints.

Standalone contour migration checkpoint: use the explicit Copy2DIR and
Mirror2DIR in Contour2D outside Sketch. Resolve named members from the
original contour definition, using Copy2DIR or Mirror2DIR as the reference
owner when they create an independent contour identity. Move preserves
that identity. The same lookup must be used by Shape3D profile provenance
so a reference from a transformed contour is accepted on its extrusion,
but not on an independent copy. Preserve the existing direct named Draft
restriction: an independently moved standalone profile remains outside
its supported scope. Standalone extrusion already obtains calculated
coordinates through entity_geometry(). Check exact source and operation
identity, named selection, arc coordinates and the existing Draft
restriction. Sketch-owned authoring remains the separate A03.11 checkpoint.

Direct IR verification: [Draft 50534606214](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50534606214)
passed (12 architecture tests and 2,720 unit tests). Run 50534494765
stopped at a docstring formatting rule; corrected in `fabac325`.
No measured CAD geometry was checked in these Draft runs.

Standalone implementation: Contour2D creates Copy2DIR and Mirror2DIR
outside Sketch. The named-reference collection and solid provenance now
use the original contour definition for names and the exact operation
that identifies the contour for ownership. Draft validation preserves
its existing standalone restriction on moved profiles. The temporary
coordinate reconstruction function remains only for sketch-owned
authoring; remove it in A03.11. The new and updated frontend tests passed in [Draft 50535971359](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50535971359). Draft 50535503537 rejected a backend import in a
frontend test. The translation assertion has been moved to the SolidCraft
unit tests, using direct IR inputs. Frontend tests only inspect authored IR.

#### A03.11 — Sketch entity ownership

**Status:** source storage and consumer migration implemented; Draft software checks passed.

First checkpoint: introduce `entity_source`, `entity_geometry` and
`entity_geometries` and migrate geometry consumers before changing the
stored entities. This keeps the current serialization unchanged during
consumer migration. The geometry accessors calculate on demand; no
second entity collection is stored. The second checkpoint changes frontend registration to retain operations.
SketchIR stores Shape2DIR expressions and validates that each evaluates to
one closed entity. Move, independent contour Copy and in-place contour
Mirror use the same operation classes inside and outside Sketch. The
old contour reconstruction function is removed. Existing entity indices
and pattern source indices are unchanged. Tests now inspect the original
operations separately from calculated geometry. Twelve affected example IR contracts now record the original operations.
The example source files and intended geometry are unchanged. More
contracts, if reported by verification, must be migrated in the same way.
The consumer-only checkpoint passed Draft 50536435092 after corrections
to import indentation and formatting. Draft 50536537193 found one
remaining Entity2DIR annotation in the frontend; corrected in 37882f48.
Draft 50536704818 passed the static checks but stopped at the OvalTube
frontend test, which still inspected a calculated position directly on
an authored expression. Updated the assertion to use entity_geometry;
added direct reference and associative pattern tests. The centered
OvalTube factory explicitly calls Move with zero offsets, so its example
also retains that operation. Draft 50536961803 stopped on two formatting
corrections in the new tests; Draft 50537052071 reached 2,704 passing unit
tests before the text test asserted the old flattened serialization. The
text test now checks the Move and calculated Text2DIR separately. The
SolidCraft Split source check also uses calculated sketch geometry.
Draft 50537219576 stopped on formatting of that check; corrected in 39c6fe91. Draft 50537337972 passed with 2,724 unit and 12 architecture tests. CAD execution remains open.

Before this change, the frontend method Sketch._move() called Entity2DIR.translated() and replaces an entry in Sketch._entities with an entity at the calculated position. The completed SketchIR did not contain the individual moves.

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

##### Solid consumer review

Reviewed the solid authoring and SolidCraft planning paths at `43bf82fa`.
The outstanding issue is not a new operation family. The public Move
method still chooses between explicit Move3DIR and a replacement position
based on the current producer. This loses the original primitive or
relative placement object for literal moves.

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

First implementation checkpoint (implemented; Draft passed): consolidate the existing literal primitive
planning eligibility so both standalone creation and direct Boolean tools
can use the same calculated primitive without losing intermediate
dependencies. The shared eligibility is owned by the SolidCraft plan's existing copy and
feature dependency collection. Both standalone creation and direct
Boolean tools use it; neither creates a replacement shape. Added direct
IR tests for Join, Cut and Intersect with two retained literal moves. Draft 50537470296 passed with 2,727 unit and 12 architecture tests.
Public authoring remains unchanged for this checkpoint. The
subsequent change to Shape3DIR.translated must update the public and
backend tests and the affected example IR contracts. Absolute at() and
relative placement are separate checkpoints within A03.12.

Second consumer checkpoint: inspect the original analytic primitive through literal Move operations for attachment, naming and additive pattern eligibility. Keep the existing symbolic pattern restrictions and exact ownership checks. Direct IR attachment and a retained literal cylinder on a non-default rectangular grid passed Draft 50538423639 (2,730 unit and 12 architecture tests). Earlier Draft 50538198743 identified the remaining immediate-child type check in Reference.frame; 17139fe0 resolves the original primitive there. Add coverage for the same-owner attachment plan and exact applied join spans, including a selected cut/join group, before changing public Move authoring.

#### A03.12 — Solid geometry operations

**Status:** public analytic primitive and relative placement Move passed Draft and source integration; full CAD verification requested. Absolute placement and annotated initial placement remain open.

Draft 50538637585 passed with 2,733 unit and 12 architecture tests before
the public authoring change. For an ordinary analytic primitive, translated()
now creates the same Move3DIR used by composite and symbolic movement.
Zero displacement retains the current IR. The source retains its constructor
anchor and exact identity; the result retains the body name. The existing
SolidCraft plan can calculate a single initial primitive command without
discarding the IR operation. The primitive constructor and public API
signatures are unchanged. Direct frontend tests cover Box, Cylinder, Cone,
Sphere and Torus, with two moves, zero displacement and exact source identity.

Draft 50593060510 passed with 2,738 unit and 12 architecture tests.

The next checkpoint applies the same Move3DIR to Attach and Align results.
Shape3DIR.literal_placement_source now provides the single literal Move
calculation for a directly constructed primitive or an existing relative
placement. The primitive-only accessor retains its previous meaning.
Reference.frame, center and orientation resolution, absolute anchor
selection and repeated-placement checks read the original Attach/Align
operation. SolidCraft uses that same calculation when it can create the
placed primitive directly; an attachment that requires observed support
cannot use this shortcut. Existing symbolic displacement behavior is not
expanded. A literal placement with existing feature, material or
appearance annotations still uses the previous representation until
presentation ownership and feature capture are migrated.
Draft 50593479083 passed 2,740 unit and 12 architecture tests; this
includes the exact Attach/Align source and command comparison tests.
The preceding two Draft runs stopped on formatting, corrected in f0872120
and b0206ff3. Four additional example contracts were migrated in b0206ff3,
bringing the primitive Move example count to 31. Request the existing
source integration layer in the branch-owned build.yml to check recorded
SolidCraft requests and the clean-install examples before starting CAD
execution. This does not change the required Ready or permanent checks.
Draft 50593584543 passed the 2,740 unit tests but source integration
collection found an obsolete BodyMoveIR import in test_split_source.py.
The clean-install API examples also found obsolete body_move tags in
Split Move and scale composition. Update the old import and serialization
tags without changing the existing assertions about partition identities,
parameters and relative displacement. Draft 50593772133 passed the clean-install
API examples and 513 source integration tests. Three slot translation tests
still inspected the old flattened sketch entity. Check the original Move2DIR
and evaluate its geometry before translating the slot; retain all existing
coordinate and dimension assertions. Draft [50593932355](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50593932355) passed 2,740 unit tests, 12 architecture tests, 516 source integration tests and the clean-install API examples. The branch-local build request now includes the backend layer to verify CAD execution with the existing complete test selection. No permanent verification or merge has been performed.
Do not enable those paths by dropping annotations or relaxing SolidCraft
ownership checks. Absolute at() remains a separate checkpoint; after a
retained primitive Move it still computes a relative displacement from the
requested datum. Example IR contracts must be migrated to record actual
authored moves, not every nonzero position. Twenty-seven example contracts
were migrated in 85cb6837 and b882b9b4; direct at() positions and the
recorded connector requests are unchanged. Draft 50592746852 and
50592900792 identified assertions that still expected a flattened Box.
The updated tests retain the calculated position checks and assert the
original source and individual displacement.

Apply the reviewed rule to all solid operation families from A03.09. Finish the public primitive Move migration and retain Moves after Attach or Align. Keep an exact zero move as a no-op where the existing contract requires it.

Check rotation, scaling, absolute at(), mirror, copy, rename, Boolean tools, features, patterns, holes, sheet metal, Split and joint results. Retain anchors, datums, parameter expressions, exact receivers, feature naming, material and appearance. Preserve each supported operation's existing result and restriction rules.

Reuse the existing Shape3DIR operation collection. Do not replace working solid operations simply to make their classes look like the planar classes. Update only the differences identified in A03.09.

#### A03.13 — Sketch operations and relationships

**Status:** open; coordinate with A07.

SketchIR.operations contains operations that belong to the sketch, such as associative patterns and mirrors. The individual Move, Mirror or Copy history of an entity belongs to that entity.

A sketch pattern references the current source entity by its stable local index, or an earlier sketch-level operation. Moving the source later must update the associated pattern as today. Retain constraints, dimensions and projections with their actual owners. Do not insert entity Move operations into the pattern index or keep a second copy of the entity history.

#### A03.14 — Component and occurrence operations

**Status:** open; coordinate with A09.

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

#### A03.15 — IR serialization and consumers

**Status:** open.

Review the JSON representation of every affected type, not just Move. Retain existing fields and tags when their meaning is unchanged; migrate names that no longer match their concrete types. Serialize the original operands and operations without a duplicate editable history or calculated geometry. Use move2d, move3d, mirror2d and copy2d as applicable. Define any necessary owner-local JSON references together with A07; do not introduce a general graph serialization format without a concrete requirement.

Update affected inspection metadata, examples, parameters, references, profile selection, compiler and CAD translators as each operation family changes.

#### A03.16 — Verify all operation families

**Status:** open.

For every family in A03.09, identify an existing test or add a new one. Check the original operation and operand identities, operation order, parameter expressions, ownership boundaries, serialization and calculated geometry. Verify that the frontend does not discard an authored operation.

Use the same geometry and supported-operation regression tests before and after the change. Compare command arguments, measured bounds and volume, feature and reference identity, parameter edits and save/reopen results. Check associative patterns before and after changing their source, independent copies and mirrors, Attach/Align and component placement.

Retain the existing tests in test_parameter_sketch_move.py, test_sketch_patterns.py (TEST-SKPAT-CHAIN-SOURCE), test_placement.py, test_split_roles_authoring.py and test_contour_transformations.py (TEST-CMIRROR-OWNED-COPY, TEST-CMIRROR-STANDALONE). Update old flattened-IR assertions without removing geometry or parameter checks. The remaining test references for paths, solid operations, assemblies and backend execution are in A06–A10.

### A04 — Builder and primitive creation

**Status:** proposed.

| Step | Proposed change |
| --- | --- |
| A04.01 | Move typed primitive argument conversion and IR construction to frontend/construction/primitives2d.py and primitives3d.py where needed. Reuse dimension_value, round_dimension and existing validation. |
| A04.02 | Keep public primitive signatures. Constructors use the prepared IR without storing duplicate dimensions. Tube and TaperedBox use the same sketch and solid construction functions as user models. |
| A04.03 | Review the final location of create_solid() and _commit_application() together. Keep one result allocation and registration path; reuse prepare_capture, atomic_registration and owner tracking. Do not restore creation.py as a forwarding module. |
| A04.04 | Public operation methods call typed construction functions. The result is the registered frontend handle, not a second model object. Use deferred imports only where needed to prevent initialization cycles. |

Do not add a public Builder API or one class containing every CAD operation. SketchBuilder and PathBuilder hold temporary state; ordinary constructors do not need a builder object.

**Verification:** test_profiles.py, test_planar_primitives.py, test_extrude.py, test_component_authoring.py and test_split_authoring.py. Verify one registered root on success, none on failure, and unchanged feature capture and root ownership after rollback.

### A05 — Sketch construction

**Status:** proposed.

| Step | Proposed change |
| --- | --- |
| A05.01 | Move Sketch into frontend/sketches/sketch.py. Keep its public workplane arguments, context manager, chain/pattern methods and solid operation methods. |
| A05.02 | Add SketchBuilder in construction/sketch.py. While the context is open, it stores the workplane, current entity IR references, sketch-level operations and unfinished path if present. Provide append_entity(), resolve_entity(), append_operation() and finish(). |
| A05.03 | Independent Shape2D holds its IR. A sketch-owned Shape2D holds only the owner and entity index. Contour2D and named references use the same lookup for vertices, segments, copy, mirror and move. |
| A05.04 | Move active sketch ContextVar and token handling to construction/sketch.py. Primitive constructors and Component query the same active scope through an accessor. |
| A05.05 | On successful exit, finish SketchIR and register it in one transaction. Release the temporary builder. If validation or registration fails, leave the handle incomplete, keep the previous model unchanged and restore the context. |

A sketch context remains single-use and cannot nest. A completed entity handle resolves the current expression at its original index; a read must not create another root. Keep the existing workplane and related-sketch restrictions.

**Verification:** test_sketch_context.py (entity collection, context restoration, invalid entity); test_contour_transformations.py (owned copy and invalid owner); test_parameter_sketch_move.py. Add a forced registration failure and identity checks before and after completion. Check that the duplicate frontend geometry fields are gone.

### A06 — Paths

**Status:** proposed.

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

Review the contour/open_chain JSON tags when implementing the common class; the previous proposal retained them as connectivity descriptions. No duplicate geometry format is required.

**Verification:** test_path.py (equivalent absolute/relative/polygon paths and symbolic closure); test_sketch_reference.py; test_sketch_dimensions.py; test_sheet_metal_frontend.py (open chain, owned chain consumption, arc rejection). Check exact path identity and that unfinished paths do not register roots.

### A07 — Patterns and references

**Status:** proposed; local address rules are required by A03.13.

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

**Status:** proposed.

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

**Status:** proposed.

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

**Status:** proposed.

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

The following remain required before acceptance:

| Area | Required evidence |
| --- | --- |
| Software | All relevant lint, format, typing, architecture, unit, API and module checks on the final implementation. |
| Integration | Source integration and example IR checks; retired imports and identifiers absent from active consumers. |
| CAD | Existing SolidCraft regression cases, including measured bounds/volume, feature and reference identity, parameter edits and save/reopen. |
| Ownership | Exact frontend-to-IR identity, one sketch history, correct component roots and rollback. |
| Documentation | Architecture document matches implemented code; current API and browser checks pass. |
| External consumers | Check the catalog, tooling and external imports or changed JSON consumers before release. |
| Permanent verification | Ready/permanent qualification and DEV integration according to the existing process. |

A03 and the local reference part of A07 must agree before sketch-level operation references are migrated. A04/A05 share the result and sketch construction rules. A06 changes both the path representation and its consumers. A10 verifies the completed work; it does not postpone required fixes from earlier steps.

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
