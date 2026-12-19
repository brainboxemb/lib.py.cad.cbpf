# Change 0455 — Shape, Sketch and model construction

**Status:** Proposed  
**Category:** Architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`

## 1. Problem and objective

The frontend has three unrelated geometry classes: Shape, Shape2D and Sketch. Shape currently represents only 3D geometry. Sketch contains code for paths, patterns, profile selection and solid creation, even though these functions are not all specific to sketches.

The IR has a similar problem. ProfileIR is used as the base for planar expressions, but SketchIR is unrelated to it. Moving a circle inside a sketch also produces a different IR structure from moving an independent circle.

This change introduces a common model for 2D and 3D geometry, separates model construction from the public Python classes and keeps authored operations in the IR. There must be only one model definition: the IR.

## 2. Reference implementations

| Source | Relevant design |
| --- | --- |
| build123d [composite.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/topology/composite.py), [build_sketch.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_sketch.py), [build_common.py](https://github.com/gumyr/build123d/blob/dev/src/build123d/build_common.py) | Curve, Sketch and Part use common geometry classes. BuildSketch manages construction. |
| build123d [operations_generic.py](https://build123d.readthedocs.io/en/stable/_modules/operations_generic.html) | Common operation functions select the appropriate geometric implementation. |
| CadQuery [shapes.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/occ_impl/shapes.py), [sketch.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/sketch.py), [cq.py](https://github.com/CadQuery/cadquery/blob/master/cadquery/cq.py) | Geometry classes are separate from the Sketch and Workplane construction interfaces. |
| PythonSCAD [pyopenscad.h](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/pyopenscad.h), [py_extrude.cc](https://github.com/pythonscad/pythonscad/blob/6e9b9b930c230126c5866d85a808d16647ea3732/src/python/py_extrude.cc) | The Python object refers to a construction node. Extrusion creates a new node referring to its source. |

CBPF uses deferred model construction, not a geometric kernel. These examples inform the division of responsibilities; their class hierarchies need not be copied. In build123d, Curve represents 1D topology. CBPF's Shape2D describes geometry in a plane, including curves and closed regions.

## 3. Proposed architecture

### 3.1 Frontend classes

| Class | Purpose |
| --- | --- |
| Shape | Base class for 2D and 3D geometry. Provides access to the existing IR definition. |
| Shape2D | Geometry in a plane. Provides operations that are valid for the particular 2D geometry. |
| Shape3D | Solid geometry. Provides solid creation, modification and composition operations. |
| Sketch | A Shape2D containing geometry, operations and relationships on a workplane. |
| Component | A collection of independent solids and component placements. It is not a Shape. |

```mermaid
classDiagram
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Shape2D <|-- Sketch
    Shape2D <|-- Circle2D
    Shape2D <|-- Rectangle2D
    Shape2D <|-- Path2D
    Shape3D <|-- Box
    Shape3D <|-- Cylinder
    Component --> "0..*" Shape3D
    Component --> "0..*" Occurrence
    Occurrence ..> Component : definition
```

This diagram shows the intended public geometry classes. The current Shape2D constructor also registers individual sketch entities. That code must be separated from the base class before Sketch can inherit from it. The exact internal class or helper that holds an independent planar expression or an entity reference remains to be decided.

The earlier proposed name Profile2D is not a general 2D base class. A profile means a closed region used by operations such as extrusion. An open path is also 2D geometry but is not a profile.

### 3.2 IR classes and terminology

| Current IR class | Proposed change |
| --- | --- |
| ProfileIR | Replace its role as a general planar base with Shape2DIR. Use the term profile only where a closed region is required. |
| SketchIR | Specialize the common Shape2DIR contract; retain the workplane, geometry, relationships and operations. |
| ShapeIR | Currently represents a 3D result. Separate its solid-specific responsibilities from any common IR geometry interface. Shape3DIR is the proposed name for the 3D result class; the exact common base and import migration remain open. |
| SketchEntityIR | Review its role as the base for positioned sketch entities. A primitive must not become sketch-specific merely because it can be used inside a sketch. |
| ProfileMoveIR and BodyMoveIR | Replace the separate definitions of common translation behavior with a shared Move operation contract. Retain the source, displacement, coordinate system and order. The concrete result representation is still open. |

```mermaid
classDiagram
    class Shape2DIR
    class SketchIR
    class Shape3DIR
    class AuthoredOperationIR
    class MoveIR
    class OperationCollection
    class OperandCollection
    Shape2DIR <|-- SketchIR
    Shape2DIR <|-- Circle2DIR
    Shape2DIR <|-- Rectangle2DIR
    AuthoredOperationIR <|-- MoveIR
    AuthoredOperationIR ..> OperandCollection
    SketchIR ..> OperationCollection
    Shape3DIR ..> OperationCollection
```

MoveIR and Shape3DIR are proposed names. The diagram does not yet define the result of every operation or introduce a new common IR base solely to mirror the frontend hierarchy.

The current [AuthoredOperationIR, OperandCollection and OperationCollection](../../../src/cbpf/ir/operations/history.py) already describe operation inputs and ordered history. Reuse these contracts instead of adding another operation tree.

### 3.3 Keep the operations in the IR

The existing code handles Move differently depending on its source.

| Source | Current IR behavior |
| --- | --- |
| Independent Shape2D | [ProfileMoveIR](../../../src/cbpf/ir/operations/profile.py) stores the original geometry and XY offset. |
| Entity in Sketch | [Sketch._move](../../../src/cbpf/frontend/sketch.py) replaces the entity with a translated value. The original Move operation is not retained. |
| Shape3D | [Shape.move](../../../src/cbpf/frontend/bodies/shape.py) and [BodyMoveIR](../../../src/cbpf/ir/shape.py) distinguish initial placement of a primitive from a relative move of a composite body. |
| Component or Occurrence | [PlacementIR](../../../src/cbpf/ir/component.py) stores an ordered placement action on an existing definition or occurrence. |

A call to move() must retain its source and displacement in the IR. The frontend and Builder must not discard that operation by replacing only the coordinates. This is a change to the IR, not just a rename of ProfileMoveIR.

For example, consider:

```python
with Sketch("Plate") as sketch:
    circle = Circle2D(d=20)
    circle.move(x=5)
    circle.move(y=3)

body = sketch.extrude(10)
```

Today the sketch stores a circle with position (5, 3). The proposed model retains the following information:

```text
Circle: diameter = 20
    Move: x = 5, y = 0
        Move: x = 0, y = 3
```

The completed SketchIR refers to the resulting entity and its operation history. ExtrudeIR refers to that completed SketchIR.

The exact storage of sketch operations must preserve the order of moves, patterns and references to their source entities. In particular, a pattern made before a move must retain its intended source according to the agreed pattern behavior. The current sketch stores entities and patterns separately; the design must resolve this before implementation.

A backend may combine both moves into the circle's initial position when creating the CAD model. It does not have to create two separate CAD features. Initial primitive placement and occurrence placement also have different execution semantics. A shared Move contract must preserve those differences.

### 3.4 Frontend, Builder, IR and Backend

```mermaid
flowchart TD
    API["Frontend: Shape / Sketch / Component"]
    Build["Builder: model construction"]
    IR["IR: geometry, parameters and operations"]
    Compiler["Compiler: collect model roots"]
    Model["ModelIR"]
    Backend["Backend: translate and execute"]
    API -->|operation and arguments| Build
    Build -->|create or extend| IR
    API -.->|reference| IR
    IR --> Compiler
    Compiler --> Model
    Model --> Backend
```

| Owner | Responsibility |
| --- | --- |
| Frontend | Accept modeling arguments, expose methods and refer to the IR. |
| Builder | Convert arguments, construct the appropriate IR, and register the result using the existing ownership services. |
| IR | Store geometry, parameters, references and operation history. Validate the model independently of the frontend. |
| Compiler | Collect the completed objects into ModelIR. Do not rebuild a geometry tree. |
| Backend | Accept ModelIR, plan CAD commands, execute them and return observed results. |

The existing [Backend.execute](../../../src/cbpf/backend/core/contracts.py) accepts ModelIR and returns Design. The backend must not depend on frontend classes.

| IR input | Current SolidCraft implementation |
| --- | --- |
| Independent planar expression | [ExtrudeTranslator](../../../src/cbpf/backend/solidcraft/translators/extrude.py) creates the required sketch plan when used as an extrusion source. A standalone planar root is currently rejected. |
| SketchIR | [SketchTranslator](../../../src/cbpf/backend/solidcraft/translators/sketch.py) and SketchExecutor create the sketch. |
| ShapeIR | [ShapeTranslator](../../../src/cbpf/backend/solidcraft/translators/shape.py) and SolidExecutor plan and execute the solid operations. |
| ComponentIR | AssemblyExecutor creates components and occurrences. |

The backend contract remains ModelIR. The proposed IR changes require corresponding changes to translators and other IR consumers; they do not require a second backend geometry hierarchy. No additional CAD capabilities are proposed here.

### 3.5 Builder design

The current construction code is distributed across several files.

| Current code | Proposed responsibility |
| --- | --- |
| Box.__init__ | Move construction of BoxIR and the solid result into model construction. |
| Sketch.__init__ and __exit__ | Use temporary construction state containing typed IR values; complete SketchIR when the context closes. |
| create_extrusion and create_solid | Reuse the existing operation construction and result creation functions. |
| authoring.py and _commit_application | Reuse root ownership, feature capture and atomic registration. |
| Component.__exit__ | Assemble ComponentIR from the existing registered objects. |
| compiler.py | Retain final ModelIR assembly. |

A frontend method should provide the source and user arguments, not construct a hierarchy of IR classes before calling the Builder.

For example, the following internal calls illustrate the proposed separation:

```python
# Public geometry object
def extrude(self, distance):
    return builder.extrude(self, distance)
```

The Builder creates the extrusion operation and result, retains the original source IR, and registers the resulting object. These are illustrative internal signatures, not a public API proposal.

| Builder form | Assessment |
| --- | --- |
| One class for all operations | Simple entry point, but risks a large class containing unrelated methods. |
| Several builders with a common base | Useful only if they actually share state or lifecycle behavior. |
| Typed construction functions, with temporary state for Sketch, Path and Component | Preferred starting point. Reuses existing functions without requiring a Builder class for every operation. |

The final choice of classes and functions is open. The Builder must not maintain a second model, a second operation history or a second registration system.

### 3.6 Store each definition once

[Shape2D](../../../src/cbpf/frontend/primitives2d/shape.py) currently stores _entity, _owner and _index. Sketch stores the same entity in _entities. A move updates both references. [Contour2D](../../../src/cbpf/frontend/primitives2d/contour.py) also reads and updates its own _entity.

An independent Shape2D should hold its IR. A sketch-owned entity should hold a reference to its owner and local identity, and obtain its current definition from that owner. The original entity and subsequent operations remain part of the IR history.

During construction, a Sketch needs a temporary collection of IR objects. When completed, SketchIR becomes the authoritative definition. The temporary collection must not remain a second editable model. The same principle applies to paths and components. The final ModelIR contains references to the completed objects, not reconstructed copies.

The current Sketch completion code sets _intent before calling register(). Check the failure path and ensure that a failed registration cannot leave a completed handle or a changed model. Reuse the existing registration transaction.

## 4. Code organization

### 4.1 Geometry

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

This is the proposed layout of the main classes. The precise location of Builder functions and shared path and reference code follows from their responsibilities. Sketch must not become the package for all 2D geometry and operations.

### 4.2 Paths

[Path2D](../../../src/cbpf/frontend/primitives2d/path.py) constructs a closed path. SketchChain constructs an open path. Both process connected line and arc segments. Share that construction code rather than keep it under Sketch.

The current ContourIR has named vertices, radii and position. OpenChainIR has explicit points and supports tangent arcs under specific conditions. Before combining these representations, map their fields and the consumers for Extrude, Fold and Contour Flange. Preserve names, parameter expressions and the distinction between open and closed paths.

### 4.3 Operations and references

| Current implementation | Proposed change |
| --- | --- |
| Sketch and Shape2D construct extrusion arguments separately | Use one extrusion construction function for supported planar sources. |
| Sketch constructs RevolveIR and sheet creation IR | Move construction to the respective operation functions. |
| Sketch and Shape construct patterns | Reuse [pattern_inputs.py](../../../src/cbpf/frontend/pattern_inputs.py) and [pattern_quantities.py](../../../src/cbpf/ir/pattern_quantities.py); identify remaining duplicated input conversion. |
| SketchPattern also represents mirror results | Review the name and compare its owner/index reference with Feature and OccurrencePattern before defining a common operation reference. |
| SketchProfileSelection | Keep profile selection separate from Sketch construction. The selection rules and owner identity must remain explicit. |

Do not add a universal result class merely to replace several names. Determine what the consumers actually share.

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

### 5.3 Design review by class group

Each group has its own design review. The group describes which classes and methods change, which code is removed or reused, what remains unchanged, and which tests verify the result. The order below is the design review order, not permission to implement the groups before their dependencies are understood.

| ID | Classes and functions | Proposed change | Design status |
| --- | --- | --- | --- |
| A01 | Shape, Shape2D, Shape3D | Rename the current 3D Shape and introduce the common frontend base. Keep solid-only methods on Shape3D. | First review proposal below |
| A02 | ProfileIR, SketchEntityIR, SketchIR, ShapeIR, AuthoredOperationIR | Define the IR geometry classes, distinguish planar geometry from closed profiles, and identify the existing operation contracts to retain. | To detail |
| A03 | ProfileMoveIR, BodyMoveIR, PlacementIR, related transformation methods | Define how Move retains its original source, displacement and order. Compare rotation, mirror and scale with the same design; keep occurrence placement distinct from material transformation. | To detail |
| A04 | Box, Circle2D and other primitive constructors; create_solid, registration and result creation | Define the Builder calls and the result returned to the frontend. Reuse typed IR constructors and the existing ownership transaction. | To detail |
| A05 | Sketch, Shape2D entity handles, sketch context | Make Sketch a Shape2D. Define how entities and operations are collected, edited and completed without maintaining a second model. Remove duplicate entity storage. | To detail |
| A06 | Path2D, Contour2D, SketchChain, OpenSketchChain, ContourIR, OpenChainIR | Define shared path construction and the open/closed geometry representation. Retain segment identity, radii, tangency and parameters. | To detail |
| A07 | SketchPattern, SketchProfileSelection, Feature, OccurrencePattern; pattern and selection IR | Separate operation identity, pattern construction and selection. Reuse existing pattern quantities and references where their meaning is the same. | To detail |
| A08 | Extrude, Revolve, Loft, sheet creation and the remaining Shape3D operation methods | Move operation-specific IR construction out of public geometry classes. Reuse the common material commit and keep the original operands. | To detail |
| A09 | Component, Assembly, Occurrence, component context and placement | Define construction and registration of component definitions and linked instances. Reuse the existing owner records and the approved transformation design. | To detail |
| A10 | Compiler, ModelIR, backend translators and executors affected by A02–A09 | Verify how the completed model reaches the backend. List each changed IR consumer and remove obsolete paths. Keep the existing Backend.execute(ModelIR) interface. | To detail |

The exact source and test changes for A02–A10 will be defined in their respective reviews. A10 is the final cross-layer review, not a plan to postpone required backend changes until all frontend changes have been implemented. Each implementation group must include the IR consumers needed to keep that group functional.

#### A01 — Frontend Shape classes

**Current code.** [Shape](../../../src/cbpf/frontend/bodies/shape.py) represents a solid result. It stores ShapeIR, captures named features, registers material results and provides solid operations. [Shape2D](../../../src/cbpf/frontend/primitives2d/shape.py) represents an independent planar expression or an entity inside Sketch. Neither inherits a common geometry class.

**Proposed classes.**

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +to_ir()
    }
    class Shape2D {
        +to_ir()
        +move()
        +extrude()
    }
    class Shape3D {
        +to_ir()
        +move()
        +rotate()
        +split()
        +fillet()
    }
    Shape <|-- Shape2D
    Shape <|-- Shape3D
```

Sketch joins Shape2D in A05, after the primitive registration and sketch construction design is agreed.

| Class | Change |
| --- | --- |
| Shape | Add a base class with one abstract method, to_ir(). No constructor, geometry fields, registration, configuration or operation implementation. The return value is the existing typed IR object, not a reconstructed model. |
| Shape2D | Inherit from Shape. Retain the current planar constructor, to_ir(), move(), Boolean operators and extrude() for this review group. A04 and A05 change their construction and entity storage. |
| Shape3D | Rename the existing Shape class. Retain its current constructor, IR field, methods and result semantics. Do not copy any of those implementations into the new base. |

No new Profile2D class is proposed in A01. Whether the concrete 2D implementation needs an additional class is decided in A04/A05 from its construction requirements.

**Method ownership.**

| Methods | A01 owner |
| --- | --- |
| to_ir() | Declared by Shape; implemented by Shape2D and Shape3D. |
| move(), Boolean operators | Existing separate 2D and 3D implementations. A03 reviews transformation IR; A04/A08 review construction. |
| extrude() | Shape2D. |
| split(), positive(), negative(), fillet(), chamfer(), draft(), shell() | Shape3D. |
| rotate(), scale(), mirror(), copy(), at(), attach(), align(), on(), pattern methods | Remain on their current classes. Do not add a method to Shape merely because its name is common. |
| configure(), set(), feature_suppress_when(), material and appearance methods | Shape3D, not the new common base. |

**Source changes.**

| Source | Change |
| --- | --- |
| frontend/shapes/shape.py | Add the common Shape class. |
| frontend/bodies/shape.py | Rename Shape to Shape3D and derive it from Shape. Change solid result allocation and solid-only type checks to Shape3D. |
| frontend/primitives2d/shape.py | Derive Shape2D from Shape. |
| 2D and 3D primitive classes | Keep the 2D base; change the 3D base to Shape3D. |
| operations/creation.py, extrusion.py, loft.py | Change 3D result types and constructors to Shape3D. |
| compilation/compiler.py | Replace the separate Shape/Shape2D root checks with Shape. Keep Sketch as a separate accepted type until A05. Use Shape3D for configuration, parameter edits and Split checks. |
| components/component.py | Use Shape3D for solid roots, configuration checks and build results. |
| Package exports | Update the internal imports and exports. Check existing test and catalog imports before deciding whether a former import path needs temporary compatibility. No new root-level public export is proposed here. |

Sections 5.1 and 5.2 identify the inspected product callers. The final package layout is still the target in Section 4.1; moving the existing concrete modules and extracting their construction functions are reviewed together with A04/A05/A08 to avoid moving the same code repeatedly.

**A01 verification.**

| Expected result | Test |
| --- | --- |
| A Circle2D and a Box are instances of Shape; only Box is a Shape3D. | Add a direct unit test of the class hierarchy. |
| An independent planar expression, a sketch and a solid can still be selected as the model root. | [test_profiles.py](../../../tests/unit/test_profiles.py): `test_load_profile_expression`; [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`; add explicit solid-root and implicit-root assertions. |
| A solid operation cannot accept planar geometry merely because both inherit Shape. | [test_profiles.py](../../../tests/unit/test_profiles.py): `test_reject_mixed_dimensions`; add a corresponding solid-side invalid operand test. |
| Component construction still accepts solids, not independent planar roots. | [test_component_authoring.py](../../../tests/unit/frontend/test_component_authoring.py): `test_component_direct_context`, `test_invalid_component_context`. |
| Extrusion still returns a solid with the exact original IR source. | [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`, `TEST-EXTRUDE-SKETCH`. |
| No change to serialized IR or CAD commands in this group. | Compare existing model and translation assertions; retain the existing regression tests. |

**Review question:** Is the common base limited to to_ir() initially, with other shared behavior assigned only after the IR and Builder designs have been reviewed? The existing source and test import compatibility scan remains open. A01 is a proposed design, not an implemented change.

### 5.4 Questions to resolve before implementation

| Question | Required technical evidence |
| --- | --- |
| Existing Shape import compatibility | Complete source and consumer scan; determine whether the former bodies.shape.Shape name needs a temporary alias to Shape3D or can be migrated directly. |
| Shape2D implementation | Check tests and external imports. Decide how to separate primitive registration from the common base without adding unnecessary classes. |
| IR geometry and Move | Identify all consumers of ProfileIR, SketchEntityIR, ProfileMoveIR and BodyMoveIR. Define the common types, operation ordering, coordinate frames and result references. Check sketch patterns, projections, constraints, profile selection, serialization and backend translation. Decide how existing serialized IR is handled. |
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
| The compiler accepts 2D shapes, sketches and 3D shapes through Shape. Solid-only operations still reject 2D geometry. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`; [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`, `TEST-EXTRUDE-SKETCH`. New targeted hierarchy and compiler assertions required. |
| Sketch entities keep their local identity and parameter dependencies. The active context is restored after failure. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`, `test_context_restored_on_error`; [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`. |
| Component scope and independent solid ownership are unchanged. | [test_component_authoring.py](../../../tests/unit/frontend/test_component_authoring.py): `test_component_direct_context`, `test_failed_scope_restores_root`, `test_invalid_component_context`. |
| Shared path construction preserves names, connectivity, closure, original parameters and completed path identity. | [test_path.py](../../../tests/unit/test_path.py): `test_equivalent_absolute_relative_and_polygon`, `test_symbolic_coincident_closure_preserves_exact_parameter_identity`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_open_chain_consumption_and_symbolic_identity`, `test_open_chain_must_finish_and_remain_open`. Add equivalence assertions for the shared path portion; explicit unfinished-chain root absence is not covered by the inspected case. |
| Frontend handles refer to the same IR definitions used by ModelIR. Sketch-owned entities have one current definition. | [test_profiles.py](../../../tests/unit/test_profiles.py): `test_independent_move_returns_new_value`, `test_boolean_is_not_contour_collection`; [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`. Add exact identity and no duplicate mutable slot checks, including active contour reads and registration failure. |
| Each authored Move retains its original source, displacement and order in IR, including moves inside a sketch. | [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`, `test_independent_rectangle_move_retains_corner_dependency`. Add tests for two successive moves and pattern composition; compare resulting CAD commands and measured geometry. Existing assertions about flattened IR must be updated to test the new representation without losing geometry or parameter checks. |
| Independent and sketch-owned contour transformations retain their behavior. | [test_contour_transformations.py](../../../tests/unit/frontend/test_contour_transformations.py): `TEST-CMIRROR-OWNED-COPY`, `TEST-CMIRROR-STANDALONE`, `TEST-CMIRROR-INVALID-OWNER`. |
| Pattern quantities and exact sources remain correct in each domain. | [test_pattern_quantities.py](../../../tests/unit/ir/test_pattern_quantities.py): `test_original_inclusive_count_is_shared`, `test_signed_pitch_is_shared`, `test_symbolic_quantities_preserve_units_and_identity`; [test_generic_pattern_source.py](../../../tests/unit/frontend/test_generic_pattern_source.py): `TEST-SOLPAT-GENERIC-SOURCE`; [test_sketch_pattern_validation.py](../../../tests/unit/frontend/test_sketch_pattern_validation.py): `TEST-SKPAT-INVALID-OWNER`; [test_occurrence_pattern.py](../../../tests/unit/frontend/test_occurrence_pattern.py): `TEST-OCCURRENCE-PATTERN-INTENT`. |
| Profile selection retains owner and exact grid index. | [test_profile_selection.py](../../../tests/unit/test_profile_selection.py): `TEST-PROFSEL-GRID-INTENT`, `TEST-PROFSEL-FOREIGN-GRID`; [test_profile_selection_validation.py](../../../tests/unit/frontend/test_profile_selection_validation.py): `TEST-PROFSEL-INVALID-GRID`. |
| Solid creation retains original operands, root consumption and history. | [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`; [test_revolve.py](../../../tests/unit/test_revolve.py): `TEST-REVOLVE-INTENT`; [test_loft.py](../../../tests/unit/test_loft.py): `TEST-LOFT-INTENT`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_sheet_base_replaces_sketch_root`, `test_fold_line_consumes_exact_sketch_and_sheet_roots`. |
| Common bases contain only shared contracts; retired paths and private scope imports are absent. | [test_architecture.py](../../../tests/static/test_architecture.py): `test_layer_dependencies`, `test_package_dependency_boundaries`; revise dependency inventory and add checks for the agreed source structure. |

Existing geometry regression references: [pattern and mirror](../../../tests/integration/forge/test_sketch_patterns_native.py), [sheet creation](../../../tests/integration/forge/test_sheet_metal_native.py), [Revolve](../../../tests/integration/forge/test_revolve_native.py), [Loft](../../../tests/integration/forge/test_loft_native.py). These are baseline test references, not results from an implementation of this Change.

Section 5.3 defines ten class-group reviews. A01 is the first review proposal; the remaining groups and the questions in Section 5.4 require further design work.
