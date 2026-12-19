# Change 0455 — Shape, Sketch and model construction

**Status:** A01 source checks passed; API ownership migration remains approved; A02 implemented; Draft source verification passed; permanent qualification pending; A03 implementation in progress; A04–A10 proposed  
**Category:** Architecture  
**Reference:** [#842](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/842), [#809](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/809)  
**Baseline:** S185, DEV `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`

## 1. Problem and objective

The frontend has separate classes for 2D and 3D geometry. Shape currently represents only 3D geometry. Sketch is a work area for constructing geometry on a plane, not a geometry object. It also contains code for paths, patterns, profile selection and solid creation that need not be owned by the work area.

ProfileIR is currently the base for planar expressions, although not all planar geometry is a closed profile. Moving a circle inside a sketch also produces a different IR structure from moving an independent circle.

This change restructures the existing CBPF library. Introduce a common model for 2D and 3D geometry, separate model construction from the public Python classes and keep authored operations in the IR. Replace obsolete classes and code paths instead of adding a second implementation. Preserve existing modeling behavior, parameter relationships and verification unless a specific change is approved. The IR remains the only model definition.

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
| Sketch | A work area that collects 2D geometry, operations and relationships on a workplane. It is not a Shape. A completed Sketch can be used as an operation source. |
| Component | A collection of independent solids and component placements. It is not a Shape. |

```mermaid
classDiagram
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Shape2D --> "0..1" Sketch : owner and index
    Shape2D <|-- Circle2D
    Shape2D <|-- Rectangle2D
    Shape2D <|-- Path2D
    Shape3D <|-- Box
    Shape3D <|-- Cylinder
    Component --> "0..*" Shape3D
    Component --> "0..*" Occurrence
    Occurrence ..> Component : definition
```

Sketch uses 2D geometry but does not inherit from it. A Circle2D remains a Shape2D whether it is constructed independently or within a sketch. Sketch collects typed IR definitions, not a second list of geometry objects. Shape2D can remain the concrete value/owner handle; no additional _PlanarValue class is needed to accommodate Sketch inheritance.

The earlier proposed name Profile2D is not a general 2D base class. A profile means a closed region used by operations such as extrusion. An open path is also 2D geometry but is not a profile.

### 3.2 IR classes and terminology

| Current IR class | Proposed change |
| --- | --- |
| ProfileIR | Replace its role as a general planar base with Shape2DIR. Use the term profile only where a closed region is required. Separate geometry from the common operation contract. |
| AuthoredOperationIR | Rename to OperationIR: the existing cross-domain abstract operand contract (A02). |
| OperationIR | Rename the existing solid-specific producer contract to Shape3DOperationIR (A02), consistent with SketchOperationIR and OccurrenceOperationIR. Retain its solid-specific behavior. |
| SketchIR | Remain a separate definition of a completed work area. Store the workplane, geometry definitions, relationships and operations. Do not inherit Shape2DIR. |
| ShapeIR | Currently represents a 3D result. Separate its solid-specific responsibilities from any common IR geometry interface. Rename the current solid class to Shape3DIR and use ShapeIR as the common geometry base (A02). |
| SketchEntityIR | Review its role as the base for positioned sketch entities. A primitive must not become sketch-specific merely because it can be used inside a sketch. |
| ProfileMoveIR and BodyMoveIR | Replace the separate definitions of common translation behavior with a shared Move operation contract. Retain the source, displacement, coordinate system and order. Use Move2DIR for planar expressions and sketch entities, Move3DIR for solids (A03). |

```mermaid
classDiagram
    class Shape2DIR
    class SketchIR
    class Shape3DIR
    class OperationIR {
        <<abstract>>
        +operands() OperandCollection
    }
    class MoveIR
    class OperationCollection
    class OperandCollection
    SketchIR --> "0..*" Shape2DIR : contains definitions
    Shape2DIR <|-- Circle2DIR
    Shape2DIR <|-- Rectangle2DIR
    OperationIR <|-- MoveIR
    OperationIR <|-- Shape3DOperationIR
    OperationIR <|-- SketchOperationIR
    OperationIR <|-- OccurrenceOperationIR
    OperationIR ..> OperandCollection
    Shape3DIR --> Shape3DOperationIR : producer
    SketchIR ..> OperationCollection
    Shape3DIR ..> OperationCollection
```

The complete proposed geometry and Move class diagrams are in A02 and A03. They distinguish geometry from the operations that produce it.

The current [AuthoredOperationIR, OperationIR, OperandCollection and OperationCollection](../../../src/cbpf/ir/operations/history.py) already describe operation inputs and ordered history. AuthoredOperationIR declares only operands(); the current OperationIR adds solid-specific behavior. Use OperationIR for the general contract and Shape3DOperationIR for the solid producer. Reuse the existing contracts instead of adding another operation tree.

Geometry describes a shape; an operation describes its creation or modification and exposes the original operands. A primitive planar seed (Circle2DIR, Rectangle2DIR or PathIR) is geometry, not an operation solely because it can be created in a sketch. A planar Boolean or transformation expression can represent both a shape and the operation producing that shape: retain the single expression object with both contracts rather than introduce a second result wrapper or duplicate its operands. Solid results retain their separate producer reference. SketchIR and ComponentIR retain their own ordered operation views.

#### Workplane and sketch relationships

A 2D shape uses local XY coordinates. Sketch defines how those coordinates are placed in the owning 3D coordinate system. Moving a 2D entity inside a sketch is different from moving the sketch's workplane.

The current implementation already has these types:

| Existing type | Role in the proposed design |
| --- | --- |
| [Plane](../../../src/cbpf/shared/geometry/plane.py) | Standard XY, XZ and YZ planes. |
| ConstructionPlane and [ConstructionPlaneIR](../../../src/cbpf/ir/construction_plane.py) | Translated and rotated plane definitions, including symbolic parameters. |
| Reference and Face | Sketch support associated with an existing solid. Retain the exact source reference rather than replace it with fixed coordinates. |
| [SketchIR](../../../src/cbpf/ir/sketch.py) | Plane/support, offset, origin, rotation, local geometry, operations, optional dimensions and projections. |
| [SketchDimensionsIR](../../../src/cbpf/ir/sketch_dimensions.py) | Existing typed dimensions and geometric constraints. |

```mermaid
classDiagram
    SketchIR --> Plane : standard support
    SketchIR --> ConstructionPlaneIR : constructed support
    SketchIR --> Reference : associative support
    SketchIR --> Face : associative support
    SketchIR --> "0..*" Shape2DIR : local geometry
    SketchIR --> "0..*" OperationIR : operations
    SketchIR --> "0..1" SketchDimensionsIR : relationships
    ExtrudeIR --> SketchIR : explicit sketch source
    ExtrudeIR --> Shape2DIR : independent planar source
```

The plane/support alternatives are mutually exclusive. Retain the existing plane and frame representation rather than introduce a second Workplane class with evaluated coordinates. Preserve the existing optional dimensions and geometric constraints; no new solver or public constraint API is part of this change.

The current [ExtrudeIR](../../../src/cbpf/ir/extrude.py) accepts SketchIR or ProfileIR. Replace ProfileIR with the appropriate Shape2DIR source in A02, retaining both source forms. An explicit sketch must retain its workplane, identity and relationships when consumed by extrusion. An independent planar expression retains its existing default XY behavior. A backend can choose the CAD commands needed for either source without changing the authored IR.

A general Node base for shapes, sketches and planes is not required by this design. Their shared ability to be referenced does not yet establish a common implementation or ownership rule.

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

A03 defines the original seed collection and single ordered operation collection. A07 defines local entity and operation addresses. A pattern made before a later seed move retains its existing associative source behavior.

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

A04–A06 select typed construction functions and temporary SketchBuilder/PathBuilder state. A09 reuses the existing component scope. The Builder must not maintain a second model, operation history or registration system.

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
  sketches/
    sketch.py
  primitives2d/
  primitives3d/
  operations/
  components/
  authoring.py
```

This is the proposed layout of the main classes. A04–A08 specify the proposed construction and operation owners. Sketch must not become the package for all 2D geometry and operations.

### 4.2 Paths

[Path2D](../../../src/cbpf/frontend/primitives2d/path.py) constructs a closed path. SketchChain constructs an open path. Both process connected line and arc segments. Share that construction code rather than keep it under Sketch.

The current ContourIR has named vertices, radii and position. OpenChainIR has explicit points and supports tangent arcs under specific conditions. A06 defines their common PathIR fields and identifies consumers for Extrude, Fold and Contour Flange. Preserve names, parameter expressions and the distinction between open and closed paths.

### 4.3 Operations and references

| Current implementation | Proposed change |
| --- | --- |
| Sketch and Shape2D construct extrusion arguments separately | Use one extrusion construction function for supported planar sources. |
| Sketch constructs RevolveIR and sheet creation IR | Move construction to the respective operation functions. |
| Sketch and Shape construct patterns | Reuse [pattern_inputs.py](../../../src/cbpf/frontend/pattern_inputs.py) and [pattern_quantities.py](../../../src/cbpf/ir/pattern_quantities.py); identify remaining duplicated input conversion. |
| SketchPattern also represents mirror results | Replace with OperationReference for exact local operation identity; retain Feature and OccurrencePattern as distinct result types (A07). |
| SketchProfileSelection | Keep profile selection separate from Sketch construction. The selection rules and owner identity must remain explicit. |

Do not add a universal result class merely to replace several names. Determine what the consumers actually share.

## 5. Impact and migration

| Current definition or consumer | Proposed change | Impact |
| --- | --- | --- |
| frontend/bodies/shape.py: Shape | Move concrete 3D class responsibility to Shape3D. | All 3D primitive subclasses, operation return types, material factories and runtime type guards. |
| frontend/primitives2d/shape.py: Shape2D | Retain the concrete 2D handle and delegate construction and registration. | Primitive subclasses, contour transformations, Boolean result creation and current direct imports. |
| frontend/sketch.py: Sketch | Keep a separate work-area class; move it to frontend/sketches/sketch.py. | Delegate temporary construction state to the sketch construction functions; preserve local source identity and existing modeling syntax. |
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
| compiler: isinstance(model, (Shape, Shape2D, Sketch, Component)) | Accept Shape, Sketch or Component. |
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

### 5.3 Implementation changes

Each step specifies the classes and code to add, change or remove. A01 and A02 are approved for implementation. A03–A10 remain proposed.

| Step | Change | Main result |
| --- | --- | --- |
| [A01](#a01--frontend-shape-classes) | Frontend Shape classes and API ownership | Shape, Shape2D, Shape3D; retire Body API category |
| [A02](#a02--ir-geometry-classes) | IR geometry and operation contracts | ShapeIR, Shape2DIR, Shape3DIR, Entity2DIR; OperationIR and Shape3DOperationIR |
| [A03](#a03--transformations-and-operation-history) | Transformations and operation history | MoveIR, Move2DIR, Move3DIR; ordered sketch operations |
| [A04](#a04--builder-and-primitive-creation) | Builder and primitive creation | Typed construction functions and one result commit |
| [A05](#a05--sketch-construction) | Sketch construction | Separate Sketch work area, one temporary construction state |
| [A06](#a06--paths) | Paths | Path2D, PathIR, PathBuilder |
| [A07](#a07--patterns-and-references) | Patterns and references | LocalSourceIR, OperationReference, ProfileSelection |
| [A08](#a08--solid-operations) | Solid operations | Operation functions own IR construction |
| [A09](#a09--components-and-occurrences) | Components and occurrences | Existing component scope and shared placement functions |
| [A10](#a10--compiler-and-backend) | Compiler and backend | One ModelIR and updated translation paths |

#### A01 — Frontend Shape classes

The current Shape class represents a solid. Shape2D represents a planar expression or an entity inside a sketch. They have no common base.

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +to_ir()
    }
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Shape2D --> "0..1" Sketch : owner and index
    Shape2D <|-- Circle2D
    Shape2D <|-- Rectangle2D
    Shape2D <|-- Path2D
    Shape3D <|-- Box
    Shape3D <|-- Cylinder
```

Shape is a fieldless abstract base. Shape2D remains a concrete geometry handle. Sketch remains a separate work area.

| Class or method | Change |
| --- | --- |
| Shape | Add an abstract to_ir() method. No move, Boolean, placement or configuration methods in this base. |
| Shape3D | Rename the existing Shape class and retain its solid-specific behavior. Its to_ir() returns the existing solid definition. |
| Shape2D | Inherit Shape and retain the current concrete handle. In A04/A05 delegate construction and eliminate duplicate entity storage. |
| Sketch | No inheritance change. A05 separates the work area from geometry construction and completed IR. |

Move the existing concrete frontend modules to shapes/shape3d.py and shapes/shape2d.py in A01. Add shapes/shape.py. Move Sketch to sketches/sketch.py in A05. Update all imports instead of keeping forwarding files. Retain the current cut function, material result allocation and operation methods when moving the files; A04/A08 change their implementation. All solid checks, including Split and Component body validation, must use Shape3D rather than the common Shape. The compiler accepts Shape, Sketch and Component separately.

The existing root-level modeling syntax (Box, Circle2D, Sketch, etc.) is unchanged. Replace the old internal class imports and the primitives3d.Shape export with the new names; do not introduce an alias that means 3D geometry in one package and general geometry in another. This is a proposed import compatibility decision. The 27 verified product callers are listed in 5.1. Update active API bindings, return and operand type declarations, source-loading tests and developer-context source references along with the class imports. Historical change records and accepted snapshots remain unchanged. The external catalog and other consumers must be checked before release.

##### A01 — Align API ownership with the frontend classes

**Maintainer decision, 2026-12-19:** The existing API owner Body means Shape3D, not the abstract Shape base and not Sketch. There is no separate Body frontend class. The active API structure must use the same class names as the implementation. This extends A01; it does not introduce a new geometry type or move operations between classes.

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

Rename the eleven operation records and their category from [api/modeling/body/](../../../api/modeling/body/) to `api/modeling/shape3d/`. Update the identifiers and references together; do not retain a second active Body category or duplicate operation records. The category title is Shape3D. Body remains a valid engineering term for the resulting solid, but is not a separate API owner.

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +to_ir()
    }
    Shape <|-- Shape2D
    Shape <|-- Shape3D
    Sketch --> Shape2D : collects
```

The generated API reference currently labels the solid-class overview Shape3D but still uses the `shape/` route. Use `shape3d/` for the Shape3D overview and its owned operations, `shape2d/` for Shape2D, and reserve Shape for the common abstract contract. Keep Sketch separate. Functional navigation (primitives, transformations, features and Boolean operations) may link to the same canonical operations, not create another owner or copy the API records.

| Source | Required change |
| --- | --- |
| `api/modeling/body/*.yml` | Move all eleven records and the category definition; update their IDs and ownership. |
| [api/api-bindings.yml](../../../api/api-bindings.yml) | Update the eleven binding keys; keep their existing Shape3D symbols and signatures. |
| `docs/dhf/specifications/`, `docs/dhf/verification/` and active metadata consumers | Find and migrate references to the retired API IDs. Preserve specification and verification IDs, relationships and executable test identities. |
| [api_pages.py](../../../modules/pages/src/forge_dev_tools/pages/content/api_pages.py), [site_data.py](../../../modules/pages/src/forge_dev_tools/pages/content/site_data.py) and current site templates | Align the generated Shape3D overview, functional navigation, routes, anchors and links. Inspect the remaining references before editing; no duplicate active category. |
| [test_modeling_api.py](../../../modules/pages/tests/test_modeling_api.py), `test_site_data.py` and API contract/developer-context tests | Verify the new IDs, binding ownership, exact operation inventory, generated links and reader navigation. |

The file list above identifies the inspected owners and the required reference scan; it is not a completed dependency inventory. Check external catalog consumers and published link compatibility before release. Accepted snapshots and historical change records are immutable. If compatibility for historical API URLs is needed, resolve it at the navigation boundary rather than adding duplicate active API definitions.

**API ownership implementation checkpoint:** Move the eleven active records and category to `api/modeling/shape3d/`, align specification/verification references, API bindings, operation inventory and current reader routes. Retain the previous route only for rendering historical inventories. The active source no longer defines a Body API owner. Verification of this checkpoint remains pending.

**A01 acceptance extension:** All eleven existing operations remain available with their current Python calls, behavior, examples and verification relationships. The active API inventory contains no `body.*` operation IDs or Body owner category. The class overview and links identify Shape3D, and the documentation and Pages checks pass. No method is moved to Shape merely because its name is common to both geometry domains. Shared operation contracts and their implementation remain in the separately reviewed A02–A10 design.

##### A01 — Remove the redundant solid creation module

The existing `frontend/operations/creation.py` contains only `create_solid()`. That function wraps one OperationIR in ShapeIR and delegates to the private `_commit_application()` function in `frontend/shapes/shape3d.py`. The latter performs all solid result allocation, feature capture, ownership registration and rollback. Extrusion, Loft, Revolve and sheet creation already use this same result path.

Remove the extra module during A01 rather than keep it until A04. Move the existing `create_solid()` function to `shape3d.py`, alongside its existing result commit. Update its callers to import from that module. Keep its signature and the implementation of the atomic commit unchanged. No new module, class, registration path or IR representation is required.

| File | Change |
| --- | --- |
| `frontend/operations/creation.py` | Delete the forwarding module. |
| `frontend/shapes/shape3d.py` | Own the existing one-operation convenience function and the existing shared result commit. |
| `frontend/operations/extrusion.py`, `frontend/operations/loft.py`, `frontend/sketch.py` | Use the same result construction function from its actual owner. |
| `tests/unit/frontend/test_material_authoring.py` | Observe the single shared commit in the actual owner for planar and solid operations; retain all rollback and operand assertions. |
| `tests/static/test_architecture.py` | Require the old module and its imports to be absent. |

A04 remains the separate review of the final typed construction functions. Do not retain or restore a forwarding module solely for a future Builder. A04 must decide the final location of solid result construction together with its actual implementation, preserving one atomic commit. This A01 cleanup only consolidates the existing function and does not implement the Builder.

**Implementation status:** Implemented on the issue branch, not yet verified. The frontend class and module changes are in commit 073f838f. The first candidate failed import ordering and the test-description checks. These have been corrected in subsequent commits; acceptance requires a successful run on the corrected source. This is an internal class and import change within Change 0455, not a new numbered milestone. The old 3D class name and internal module paths are retired; existing model constructors and methods remain available. No IR or backend changes in A01.

**Verification:** test_profiles.py:test_reject_mixed_dimensions and test_load_profile_expression; test_sketch_context.py:test_loader_accepts_sketch; test_component_authoring.py:test_invalid_component_context; test_split_authoring.py:TEST-SPLIT-INTENT. Add direct class hierarchy tests and a solid-side rejection of planar operands. The compiled IR and generated CAD commands do not change in A01.

#### A02 — IR geometry classes

Use the same geometry terminology in the IR. The frontend and IR are not two copies of the model: a frontend object refers to its IR object. Separate the geometry hierarchy from the cross-domain operation hierarchy in the same step. Rename the existing operation contracts without introducing additional history structures. The maintainer approved implementation of A02 on 2026-12-19. Verification remains separate.

```mermaid
classDiagram
    class ShapeIR {
        <<abstract>>
        +to_dict()
    }
    ShapeIR <|-- Shape2DIR
    ShapeIR <|-- Shape3DIR
    Shape2DIR <|-- Entity2DIR
    SketchIR --> "0..*" Shape2DIR : contains definitions
    Shape2DIR <|-- Boolean2DIR
    Shape2DIR <|-- Move2DIR
    Entity2DIR <|-- Circle2DIR
    Entity2DIR <|-- Rectangle2DIR
    Entity2DIR <|-- PathIR
    class OperationIR {
        <<abstract>>
        +operands() OperandCollection
    }
    OperationIR <|-- Boolean2DIR
    OperationIR <|-- MoveIR
    OperationIR <|-- Shape3DOperationIR
    OperationIR <|-- SketchOperationIR
    OperationIR <|-- OccurrenceOperationIR
    MoveIR <|-- Move2DIR
    Shape3DIR --> Shape3DOperationIR : producer
    OperationIR ..> OperandCollection
    OperationCollection ..> OperationIR : ordered originals
```

| Current class | Proposed change |
| --- | --- |
| ShapeIR in ir/shape.py | Rename the existing solid dataclass to Shape3DIR. Keep its geometry, position, anchor, metadata, producer and history behavior. Add a fieldless abstract ShapeIR base with to_dict(). |
| ProfileIR in ir/primitives2d/profile.py | Replace with Shape2DIR as the planar geometry base. It is not necessarily a closed region. |
| SketchEntityIR | Rename to Entity2DIR. Keep position, with_position(), translated() and solver seed methods for positioned geometry. Primitives do not belong exclusively to Sketch and do not inherit OperationIR. |
| SketchIR | Retain as a separate work-area definition. Keep plane, ordered geometry, operations, constraints and projections. A03 changes the history representation. |
| Boolean2DIR | Inherit Shape2DIR and OperationIR. Retain receiver and tool in the same planar expression. Reject open paths and a whole Sketch as planar Boolean operands. |
| AuthoredOperationIR | Rename to OperationIR. Retain its abstract operands() contract across planar expressions, solid producers, sketch operations and occurrence operations. |
| OperationIR (existing solid producer) | Rename to Shape3DOperationIR. Retain to_dict(), lineage, material dependencies, named feature eligibility, datum and other existing solid-specific behavior. Shape3DIR refers to this producer. |
| SketchOperationIR, OccurrenceOperationIR | Retain their domain-specific contracts and inherit the renamed general OperationIR. |
| OperandCollection, OperationCollection | Retain ordered original operand and operation identity. General operation collections use OperationIR; solid-specific collections use Shape3DOperationIR. Do not copy operation history into the frontend. |

##### Source organization

- `ir/geometry.py`: common geometry bases.
- `ir/shape.py`: retain the solid implementation as `Shape3DIR`.
- `ir/primitives2d/`: keep planar coordinate helpers with their geometry owner.
- `ir/operations/history.py`: retain both operation contracts.

##### Migration

- Remove `ProfileIR`, `SketchEntityIR` and `AuthoredOperationIR`.
- Replace references to the former solid-specific `OperationIR` with `Shape3DOperationIR`.
- Use `OperationIR` for the common operation contract.
- Remove obsolete imports and aliases.
- Retain `ProfileMoveIR` until A03 and the separate path types until A06. The diagram includes their proposed replacements for context.

##### Geometry and operation boundaries

- Primitive geometry and sketch seeds are not operations.
- Preserve direct traversal of geometry, parameters and references, including serialization and backend processing.
- Explicit operations retain their original operands.
- Check every planar subclass and consumer of `operands()` before removing the operation contract from the geometry base.
- Do not introduce a universal Node class, a primitive creation operation, a second producer tree or a `Shape2DOperationIR` base without a demonstrated shared contract.

##### Profile validation

`Shape2DIR.is_profile_expression()` identifies a planar material expression, not whether a backend can solve the region.

- Standalone material expressions: valid.
- Open paths: invalid.
- `Boolean2DIR`: both operands must be valid profile expressions.
- `SketchIR`: separate extrusion source with its existing sketch-specific validation.

Retain the existing CAD capability restrictions.

##### Affected consumers

- Component ownership: `OwnerObject` and `owner_dict`.
- Model validation: `ModelIR`.
- Extrusion inputs: `ExtrudeIR.source`.
- Neutral references, parameter traversal, configuration and drawing.
- Solid history and result references: use `Shape3DIR`.
- Solid producers, translators and history collection bounds: use `Shape3DOperationIR`.
- Cross-domain operation consumers: use `OperationIR`.
- Check imports, exports, subclasses, annotations, runtime type checks and generic bounds for both renamed operation contracts.

Preserve the existing inspection JSON keys for unchanged definitions. Do not emit alternate model types.

##### Verification

**Existing tests**

- `test_profiles.py`: `test_load_profile_expression`, `test_reject_mixed_dimensions`.
- `test_sketch_reference.py`: TEST-SKREF-IDENTITY, TEST-SKREF-FOREIGN.
- `test_sketch_dimensions.py`: TEST-SKDIM-INTENT.
- `test_extrude.py`: TEST-EXTRUDE-SOURCE.

**Additional IR tests**

- Verify class inheritance and open/closed profile restrictions.
- Verify that primitive geometry seeds do not inherit `OperationIR`.
- Verify that planar Boolean and transformation expressions implement `OperationIR`.
- Verify the common operand contract across solid, sketch and occurrence operations.
- Verify original operand identity, ordered operation history and unchanged serialization for unaffected definitions.
- Construct and validate IR objects without importing the frontend.

##### Implementation checkpoint — 2026-12-19

- Operation contracts renamed; planar seeds separated from operation inheritance: [d969979e](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/d969979e163443d696baccf58e918f3dd2dd3620).
- The first Draft run exposed an A01 definition-order violation. Move `create_solid()` before private helpers without changing behavior: [1a540460](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/1a5404605ca641a383e7bf254b9d745f01134b98).
- [Draft 50510155022](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50510155022): 31.7 s focused verification; 11 architecture tests and 2,710 unit tests passed. No CAD execution or permanent qualification was requested by this Draft.
- Geometry hierarchy implemented; common geometry ownership and solid-specific checks migrated. Direct IR hierarchy and open-profile tests added. `ProfileMoveIR` and separate path types remain for A03/A06.
- Updated the architecture description and IR inspection concept inventory. The first complete software gate passed source checks but stopped at the concept/export mismatch; the inventory now matches the exported geometry classes.
- [Draft 50512213135](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50512213135), source commit [fa36c555](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/fa36c55541e5282303f55faa44b321804605242e): all eleven focused checks passed in 31.9 s, including 12 architecture tests and 2,712 unit tests.
- Permanent qualification, source integration and CAD execution remain outstanding. A01 Body API category/ID migration remains separate and open. The A03 operation naming and origin ownership adjustment is separate from the remaining transformation/history implementation. A04–A10 are not implemented.

#### A03 — Transformations and operation history

##### Operation naming and origin ownership

| Previous class | Decision | Responsibility |
| --- | --- | --- |
| RigidDatumOperationIR | Rename to DatumPreservingOperationIR | Preserve an existing associative datum, including its position and orientation relative to its source. Move and Rotate transform the datum; Rename leaves it unchanged. |
| AuthoredOriginIR | Remove | Shape3DOperationIR provides optional origin_coordinates(). When no operand-derived origin is supplied, Shape3DIR uses its own position. |
| SourceOperationIR | Retain | Provide the shared source origin and default receiver lineage for operations on an existing solid. |

- Retain the existing datum eligibility and material restrictions.
- Do not change serialized operation tags or public modeling signatures in this naming and ownership adjustment.
- Keep Move history, planar copies and sketch operation ordering separate from this adjustment.

```mermaid
classDiagram
    class MoveIR {
        <<abstract>>
        source
        offset
    }
    OperationIR <|-- MoveIR
    OperationIR <|-- Shape3DOperationIR
    Shape3DOperationIR <|-- SourceOperationIR
    SourceOperationIR <|-- DatumPreservingOperationIR
    MoveIR <|-- Move2DIR
    MoveIR <|-- Move3DIR
    Shape2DIR <|-- Move2DIR
    DatumPreservingOperationIR <|-- Move3DIR
    SketchIR --> Move2DIR : ordered operations
    Shape3DIR --> Move3DIR : producer
```

Use one shared MoveIR contract for source and displacement, with one concrete planar operation and one concrete solid producer. Their result types differ; Move3DIR must retain the existing solid lineage, datum and material restrictions. Do not introduce a third SketchMoveIR. PlacementIR remains an ordered action on an occurrence, not a new geometry result; reuse the same numeric displacement validation but keep its target and placement semantics.

| Current code | Change |
| --- | --- |
| ProfileMoveIR | Replace with Move2DIR(source: Shape2DIR, offset: XY). Preserve the exact input and symbolic displacement. |
| BodyMoveIR and ShapeIR.translated() | Replace with Move3DIR(source: Shape3DIR, offset: XYZ). Retain nonzero relative moves, including a literal move of a primitive; do not discard the operation by changing only position. Keep the existing solid restriction checks. An exact zero displacement is a no-op for a solid where the existing contract returns the original definition. |
| Sketch._move() | Construct the same Move2DIR used outside a sketch and append it to the sketch operation collection. The entity handle still refers to its original local index. |
| ProfileMoveIR lowering, ShapeTranslator and plan_transform | Use the new Move types. Resolve leading literal primitive moves as initial placement where that preserves the current CAD result; preserve ordered composite moves, exact datum and result identity. |
| Rotation, mirror, scale | Keep their distinct parameters, source types and existing capabilities. Share the existing rotation/scalar normalization and operand contract. Existing explicit solid and sketch copy operations retain their original nodes. Replace the eager contour reflection and independent contour copy with Mirror2DIR(source, axis) and Copy2DIR(source) expressions; use the same expressions for standalone and sketch-owned contours. Do not add a generic transformation record containing unused fields. |

**Sketch history.** The immutable SketchIR stores its original entity definitions once, in seeds, and one ordered operations tuple containing entity transformations and associative copy operations. A Move2DIR or an in-place Mirror2DIR refers to the previous exact entity expression. To resolve an entity, start with the seed at its stable local index and apply the ordered operations that update that entity. Copy2DIR creates an independent entity at a new index and retains the exact source expression at the time of copying; the later modification of the original does not change the copied contour. Its creation expression is that new entity's seed. Associative sketch mirror/pattern operations continue to refer to the current source identity; they do not have the independent-copy semantics. Reject a move whose source is absent or ambiguous in this owner. An immutable earlier result is history, not another current entity.

Expose entity_source(index) for the current expression and entity_geometry(index) for its derived positioned primitive, used only for validation or CAD translation. The entities view returns the current expression objects; it is not an independently stored collection. The original seed and Move nodes are kept in the model. There is no separate mutable _patterns history. Pattern sources use the local entity index or a preceding operation index (A07). Existing pattern source association is retained: moving its seed later updates the associated pattern as today. Record the original Python operation order in the IR even if the backend places the final seed before issuing pattern commands.

For example, circle.move(x=5).move(y=3) retains two Move2DIR objects with their original offsets. A subsequent extrusion refers to the completed SketchIR. A standalone moved circle uses the same Move2DIR, without a sketch owner.

The inspection output for changed transformation/history definitions uses explicit move2d/move3d, mirror2d and copy2d operation tags and a sketch seeds/operations representation. Do not emit both the old flattened geometry and a second editable history. The exact owner-local address in the serialized operation is derived from the same source identity, not stored as another geometry object. Existing unaffected definition formats remain unchanged.

**Consumers:** ir/sketch.py, sketch_pattern.py, sketch_reference.py, sketch_dimensions.py, profile_selection.py, automatic_patterns.py, parameter traversal, named_references.py, ExtrudeTranslator, SketchTranslator, SketchExecutor, ShapeTranslator, plan_transform and their tests. Shape placement and datum code must be checked for its existing leading-move handling, especially primitive at(), Split and material restrictions.

**Verification:** test_parameter_sketch_move.py:test_parametric_sketch_entity_move and test_independent_rectangle_move_retains_corner_dependency; test_sketch_patterns.py:TEST-SKPAT-CHAIN-SOURCE; test_placement.py:test_pose_order_and_absolute_position; test_split_roles_authoring.py. Add exact original-source and offset assertions for two moves, a pattern before and after a seed move, independent and owned copies and mirrors, and literal primitive moves. Use test_contour_transformations.py:TEST-CMIRROR-OWNED-COPY and TEST-CMIRROR-STANDALONE to retain named vertices, symbolic reflection and copy independence. Compare the CAD command parameters, measured bounds and volume, named datum references and parameter edits with the existing behavior. The IR format changes; do not simply remove previous geometry assertions.

##### Implementation checkpoints

- [35e37d82](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/35e37d82b29b72e4137cd21600edbe80678efb0c): rename the datum-preserving operation and consolidate origin ownership.
- [Draft 50515141917](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50515141917): all focused checks passed in 26.1 s (12 architecture tests and 2,712 unit tests).
- Introduce the common `MoveIR` source/displacement contract and rename the existing concrete operations to `Move2DIR` and `Move3DIR`. Keep the existing operand roles and validation.
- Align the active inspection format with the renamed operations: `profile_move` → `move2d`, `body_move` → `move3d`. Update expected IR examples, tests and API evidence bindings together. No legacy aliases or duplicate output fields.
- Review A01/A02 inspection output: frontend-only class names do not appear in model JSON; the common abstract ShapeIR/Shape2DIR contracts do not introduce new serialized nodes. Retain the existing geometry and position fields of Shape3DIR. Solid API evidence references use `cbpf.ir.Shape3DIR` rather than the abstract `cbpf.ir.ShapeIR`. The A01 API category and route migration is addressed in the separate implementation checkpoint below.
- Migrate product references, tests, inspection API concepts and architecture diagrams. Verify the removed names are absent from product source.
- Draft 50517218291 skipped software qualification and is not evidence for the Move migration. The subsequent source-changing [Draft 50517529545](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50517529545) passed all focused checks in 42.3 s (12 architecture tests and 2,712 unit tests); retired class names are now checked in product source and unit tests.
- Implement literal Move3DIR construction for an analytic primitive and a derived original-seed/displacement query. Retain the exact source objects and offsets; do not store a second geometry definition. Resolve original primitive anchors and cardinal supports from that history. SolidCraft may fold an untracked literal primitive chain into initial placement, but must keep ordered native moves when an intermediate identity or metadata is required.
- Remaining: route public primitive Move through this IR, migrate the existing authoring and example expectations, retain attached-primitive moves, implement sketch-local transformation/copy history and stable references, migrate sketch history serialization and verify CAD lowering. No new modeling capability is claimed.

#### A04 — Builder and primitive creation

Choose typed construction functions, plus temporary builders for objects created over several calls. Do not add one Builder class with every CAD operation or a base class inherited by geometry objects.

```mermaid
flowchart LR
    Box["Box / Circle2D"] --> Create["Primitive construction"]
    Shape["Public geometry method"] --> Op["Operation construction"]
    Create --> IR["Typed IR"]
    Op --> IR
    IR --> Commit["Result creation and existing registration"]
    Commit --> Handle["Frontend handle"]
```

| Owner | Change |
| --- | --- |
| frontend/construction/primitives2d.py and primitives3d.py | Move existing typed argument conversion and primitive IR construction here. One function per existing primitive where needed; reuse dimension_value, round_dimension and existing IR validation. Return the prepared IR definition to the frontend constructor. |
| Public Box, Circle2D, Rectangle2D, other primitive classes | Keep public signatures. Delegate construction; do not assemble nested IR or duplicate dimensions in instance fields. Composite primitive factories such as Tube and TaperedBox use the same sketch and solid operation construction as user code, not a separate path. |
| Solid result construction (final location to be reviewed in A04) | Own solid result allocation and commit. Review moving create_solid and _commit_application together from the solid class module into the typed construction package; reuse prepare_capture, atomic_registration and existing owner tracking. Its typed inputs are the prepared operation/results and the exact consumed frontend handles. Do not restore the retired creation.py forwarding module. |
| authoring.py | Keep one scope and owner registry. Do not register an IR root separately from its frontend handle. Do not introduce a global Builder object containing model state. |
| Shape3D constructor | Receive the prepared solid IR and commit once. Result creation can allocate the handle without calling the public primitive constructor, as _commit_application already does. |
| Operation methods | Delegate to functions in operations/ (A08). Functions return the final handle from the existing result commit. Use deferred access to the result class inside the construction function where needed to prevent reciprocal module initialization. |

Primitives2D/3D construction functions are internal. No generic dictionary of operation names or public Builder API. A05 and A06 define the temporary sketch and path construction state. Configuration, parameters and feature capture remain typed and use the same authoring scope.

**Verification:** test_profiles.py:test_independent_planar_values_and_operators; test_planar_primitives.py; test_extrude.py:TEST-EXTRUDE-SOURCE; test_component_authoring.py:test_failed_build_restores_root; test_split_authoring.py:TEST-SPLIT-STALE. Add tests that a constructor registers exactly one root and an invalid constructor or commit registers none; named feature capture and consumed roots survive rollback.

#### A05 — Sketch construction

```mermaid
classDiagram
    Shape <|-- Shape2D
    Sketch --> "0..1" SketchBuilder : only while open
    Sketch --> "0..1" SketchIR : when completed
    Shape2D --> "0..1" Sketch : owner and index
    Shape2D --> "0..1" Shape2DIR : independent value
    SketchBuilder --> Entity2DIR : original seeds
    SketchBuilder --> OperationIR : ordered operations
```

| Class or function | Change |
| --- | --- |
| Sketch | Keep the public name, workplane arguments, context manager, chain/pattern methods and solid operation methods. Delegate construction and operations. Do not inherit Shape. to_ir() returns the completed SketchIR. No independent _entities, _patterns or _chain collections on this public handle. |
| SketchBuilder in construction/sketch.py | Own the open sketch's typed workplane information, seeds and operations, and any unfinished path reference. Provide append_entity(), resolve_entity(), append_operation() and finish(). Store only IR values and their local addresses. |
| Shape2D in shapes/shape2d.py | For a standalone object hold its Shape2DIR. For an owned object hold owner and index, not a separate _entity field. Its current definition is obtained from the open builder or completed SketchIR. move() delegates to A03; Boolean operations retain their existing outside-sketch restriction. |
| Active sketch scope | Move the existing ContextVar and token management into construction/sketch.py. Primitive constructors and Component ask for the active scope through an accessor rather than importing a private variable from Sketch. No second sketch context. |
| Sketch.__exit__ | Validate and finish the draft, register the completed handle in one transaction, then release the draft and restore the context. A failure leaves the handle incomplete and the original model unchanged. |
| Contour2D and named references | Use the shared entity lookup for move, copy, mirror, vertices and segments. Remove direct reads and writes to a second _entity slot. |

The public usage remains unchanged:

```python
with Sketch("Plate") as sketch:
    circle = Circle2D(d=20)
    circle.move(x=5)

body = sketch.extrude(10)
```

Circle2D is a Shape2D. Sketch is the work area in which its definition and operations are collected. Extrusion consumes the completed SketchIR and produces a Shape3D; it does not turn Sketch into a shape. The same extrusion construction function accepts independent Shape2DIR or completed SketchIR, with the appropriate validation for each.

A sketch context is single-use and cannot nest, as today. A finished entity handle resolves the current expression at its original index; a read does not register or recreate geometry. Related sketches and explicit workplanes retain the existing IR restrictions. Component context remains separate from the sketch entity collection.

**Verification:** test_sketch_context.py:test_sketch_collects_each_entity_once, test_context_restored_on_error, test_invalid_entity_does_not_register; test_contour_transformations.py:TEST-CMIRROR-OWNED-COPY, TEST-CMIRROR-INVALID-OWNER; test_parameter_sketch_move.py. Add a forced failure at final registration and exact identity checks before/after completion. The temporary builder must be released and the old duplicated entity storage absent.

#### A06 — Paths

```mermaid
classDiagram
    Shape2D <|-- Path2D
    Path2D <|-- Polygon2D
    Path2D ..> PathIR
    PathBuilder ..> PathIR : completes
    Entity2DIR <|-- PathIR
    PathIR *-- PathVertexIR
    PathIR *-- LineSegmentIR
    PathIR *-- ArcThroughSegmentIR
    PathIR *-- TangentArcSegmentIR
```

Use one completed PathIR with vertices, segments, position and closed. Use one PathBuilder for incremental construction and for normalizing the existing declarative Path2D input. A path is geometry, not a Sketch operation.

| Current representation | Target |
| --- | --- |
| ContourIR | PathIR(closed=True), with ordered named vertices, optional corner radii and line/three-point arc segments. |
| OpenChainIR | PathIR(closed=False), with ordered points represented as vertices, no corner radii under current rules, and line/three-point/tangent arcs. Unnamed open vertices stay unnamed. |
| ContourVertexIR | PathVertexIR(point, name, radius); require names on closed paths, preserve existing names and generated fillet names. |
| SketchChain | Replace with PathBuilder. Retain line_to(), tangent_arc_to() and finish(). Do not tie the segment construction algorithm to Sketch. |
| OpenSketchChain | Replace with a completed Path2D handle bound to the exact sketch/path identity. Preserve contour_flange() as a delegating operation method on that handle. |
| Contour2D | Remove this intermediate class. Move vertices, segments, copy and mirror to Path2D, retaining their current closed-path restrictions. Polygon2D inherits Path2D and delegates its point-based construction to PathBuilder; it does not call the declarative Path2D constructor. |

PathIR validates connected segment order. Closed paths have as many segments as vertices; open paths have one more vertex than segment. Preserve explicit closing-segment rules, symbolic endpoint equality, allowed corner radii, tangent-arc predecessor rules and zero-length rejection. No new standalone open-path or mixed open/closed sketch support is authorized. The existing public Path2D(elements) continues to require Close; Sketch.chain()/line() use the same builder in open mode. A completed open path cannot be extruded as a closed profile. In SketchIR, store the open path at the sole entity index rather than in a separate open_chain field. An open_path property derives the existing open-path role from the single PathIR with closed=False; it does not store another definition. The existing sketch restrictions still apply. The completed Path2D handle returned by finish() refers to that exact owner and index. Adapt reference resolution so an old open-chain reference maps to the sole path and does not become an independent root.

Move shared segment and name handling out of Sketch into construction/path.py and ir/primitives2d/path.py. Update contour, sketch, reference and dimension consumers, ContourTranslator, the open-path translation currently in SketchTranslator, named references, Fold, Path Flange and Contour Flange. Retire ContourIR, OpenChainIR, ContourVertexIR, Contour2D, SketchChain and OpenSketchChain; retain the method syntax, but imports of the retired classes change. The serialization of unchanged closed/open paths can retain their existing contour/open_chain tags; these tags describe connectivity, not two stored models.

**Verification:** test_path.py:test_equivalent_absolute_relative_and_polygon and test_symbolic_coincident_closure_preserves_exact_parameter_identity; test_sketch_reference.py:TEST-SKREF-CLOSED and TEST-SKREF-OPEN; test_sketch_dimensions.py:TEST-SKDIM-OPEN; test_sheet_metal_frontend.py:test_open_chain_consumption_and_symbolic_identity, test_open_chain_must_finish_and_remain_open, test_sheet_path_flange_consumes_owned_chain, test_path_flange_rejects_arc_without_consuming_roots. Add direct path structure tests for both input styles and exact source consumption.

#### A07 — Patterns and references

| Current class or function | Proposed change |
| --- | --- |
| PatternSourceIR(index, pattern) | Replace with LocalSourceIR(kind, index), where kind is entity or operation. Resolve entity references by stable local index and operation references by index in the one ordered operation collection. Reject foreign, out-of-range and forward operation references. |
| SketchPattern | Replace with OperationReference(owner, index). A mirror can return this handle without pretending to be a pattern. It refers to one exact operation; select()/exclude() delegate to the profile selection function and are valid only for a selectable grid. |
| SketchProfileSelection | Rename to ProfileSelection. Retain the exact source owner and the existing typed selection definition, not copied geometry. PointProfileSelectionIR and PatternProfileSelectionIR remain distinct selection forms. |
| Feature | Keep its existing named solid operation and feature-capture responsibility. It refers to a solid history snapshot, not an index in a sketch. |
| OccurrencePattern | Keep as the result of a linked occurrence producer, not an individual occurrence or a sketch operation reference. |
| Pattern construction | Share rectangular_inputs, pattern_quantities and scalar conversion among planar, solid and occurrence operations. Move sketch pattern construction from Sketch to operations/pattern.py. Keep distinct result and operand types where needed. |

```mermaid
classDiagram
    OperationReference --> Sketch : owner
    OperationReference --> LocalSourceIR : operation address
    ProfileSelection --> PatternProfileSelectionIR
    ProfileSelection --> Sketch : owner
    Feature --> Shape3DIR : exact history result
    OccurrencePattern --> OccurrencePatternIR : occurrence producer
    OperationIR ..> OperandCollection
```

There is no new common frontend reference base for these three handles: their consumers and identity semantics differ. Generalize the existing IR operand and operation-collection contracts instead of wrapping every reference in another object. PatternProfileSelectionIR refers to the index in SketchIR.operations, not an index in a second pattern history. Backend planning derives the required pattern command indices from the ordered collection. Preserve original-inclusive count, independent spacing/extent choices, suppression, complement selection and parameter identity.

**Verification:** test_sketch_patterns.py:TEST-SKPAT-GRID-COUNT, TEST-SKPAT-CHAIN-SOURCE; test_sketch_pattern_validation.py:TEST-SKPAT-INVALID-OWNER; test_profile_selection.py:TEST-PROFSEL-GRID-INTENT, TEST-PROFSEL-FOREIGN-GRID; test_generic_pattern_source.py:TEST-SOLPAT-GENERIC-SOURCE; test_occurrence_pattern.py:TEST-OCCURRENCE-PATTERN-INTENT; test_pattern_quantities.py:test_original_inclusive_count_is_shared. Add mixed Move/pattern operation index tests and negative references to non-copy operations. Old SketchPattern/SketchProfileSelection imports are retired in the proposed target; existing method syntax stays.

#### A08 — Solid operations

Public classes define the available methods and delegate construction. The operation functions accept the original handles and public arguments, validate ownership, construct typed IR and call the existing result commit. Keep the current distinction between an independent operand and an operation applied to an existing solid.

| Current methods | Construction owner and change |
| --- | --- |
| Shape2D.extrude(), Sketch.extrude() | operations/extrusion.py: accept the planar source handle and supported arguments, normalize extents and selection once, construct ExtrudeIR and use create_solid. Keep the currently different accepted argument sets. |
| Sketch.revolve(), Loft() | operations/revolve.py and loft.py: retain exact source and axis/section order; use create_solid. No new public Revolve or Loft variants. |
| Sketch.sheet_metal(), contour_flange(), Shape3D.fold/flange/hem/path_flange/perforate | operations/sheet_metal.py: shared sheet rule conversion, typed sheet operation construction and existing material receiver checks. |
| Solid join/cut/intersect, applied holes/plastic features and joint cut | operations/application.py and the single result construction owner selected in A04: retain Operand, Application and prepared ordered results. Use the same material commit; do not replace the exact receiver/tool contract with generic request dictionaries. |
| Shape3D.move/rotate/scale/mirror/copy/at/attach/align/on | operations/transforms.py: delegate conversion and the agreed IR construction from A03. Keep exact source, datum and result restrictions. |
| Shape3D.linear/rectangular/circular/path_pattern | operations/pattern.py: reuse A07 conversion and source selection. |
| Shape3D.fillet/chamfer/draft/shell/split, positive/negative result selection | operations/modifiers.py: construct the existing typed operations; retain the Split sibling identity and current-root activation path. |
| configure(), set(), feature_suppress_when(), naming, material and appearance | Existing configuration, parameter edits and presentation owners construct their typed metadata. Do not move these into a universal geometry operation class. |

These are construction functions, not backend translators. Keep the existing neutral validation in IR, and keep backend restrictions in the backend. The return value is the exact Shape3D handle created from the prepared IR, not a separate operation model. Preserve existing public method names and signatures. Remove the old construction bodies as the functions replace them.

**Verification:** test_extrude.py:TEST-EXTRUDE-EXTENT and TEST-EXTRUDE-SOURCE; test_revolve.py:TEST-REVOLVE-INTENT, TEST-REVOLVE-NAMED-INTENT; test_loft.py:TEST-LOFT-INTENT; test_sheet_metal_frontend.py:test_sheet_base_replaces_sketch_root; test_recursive_feature_composition.py:TEST-SOLPAT-RECURSIVE-IR; test_split_authoring.py:TEST-SPLIT-INTENT; test_surface_placement.py. Retain the corresponding backend planning and measured geometry cases. Test exact inputs, invalid ownership and unchanged root state on failure for each moved construction family.

#### A09 — Components and occurrences

```mermaid
classDiagram
    class _Placement {
        +to_ir()
        +move()
        +rotate()
        +copy()
    }
    _Placement <|-- Component
    _Placement <|-- Occurrence
    Component <|-- Assembly
    Component ..> ComponentIR
    Occurrence ..> OccurrenceIR
    OccurrenceIR --> ComponentIR : definition
    ComponentIR --> Shape3DIR : owned material
    PlacementIR --> ComponentIR : target
    PlacementIR --> OccurrenceIR : target
```

Keep the existing _Placement base because Component and Occurrence already use one implementation for physical placement. Do not make them inherit Shape. A component definition and its occurrences must remain distinct.

| Current code | Change |
| --- | --- |
| Component.__enter__/__exit__ | Move component definition assembly to construction/component.py. Reuse collect_component() from authoring.py, with the same parent restoration and exact local roots. Finish ComponentIR from the original IR definitions and ordered actions. Do not add a second component builder tree. |
| Component._roots | Use the existing scope while open; release the temporary root collection after successful completion. The completed ComponentIR is the definition. Preserve typed configuration, parameter edits, anchors and presentation metadata until incorporated in the model. |
| Occurrence constructor, copy and instance | Construct OccurrenceIR through the same component construction owner; reuse the existing owner-local definition cache and exact source checks. Do not clone the definition for each occurrence. |
| _Placement methods, _place, _relative_place and _attach | Keep one public implementation and delegate to typed placement/joint construction functions. PlacementIR retains ordered move/rotate/at actions and exact target; JointIR retains both endpoints. Use A03 displacement/rotation conversion. |
| Assembly | Keep named assembly definitions and the existing unnamed sibling selection distinct. An unnamed sum is not another physical occurrence. |
| Occurrence pattern | Preserve the terminal result semantics and source-before-pattern restrictions from A07. |

Reuse existing atomic registration and the component definition registry. A failed component or instance construction must not leave a completed definition, cached instance or registered root. Compiler and AssemblyExecutor consume the same completed definitions.

**Verification:** test_component_authoring.py:test_component_direct_context and test_failed_scope_restores_root; test_component_instances.py:test_instances_share_canonical_arguments_but_not_placement, test_failed_instance_does_not_cache_or_register; test_placement.py:test_shared_placement_preserves_action_and_reference_identity, test_shared_attach_retains_exact_joint_endpoints; test_occurrence_pattern.py:test_source_actions_after_pattern_are_atomic; test_nested_components.py. Retain existing pose and linked-definition geometry verification.

#### A10 — Compiler and backend

```mermaid
flowchart LR
    Handles["Frontend handles"] --> Compiler["compiler.py"]
    Definitions["Existing typed IR"] --> Compiler
    Compiler --> Model["ModelIR"]
    Model --> Backend["Backend.execute"]
    Backend --> Sketch["SketchTranslator / SketchExecutor"]
    Backend --> Solid["ShapeTranslator / SolidExecutor"]
    Backend --> Assembly["AssemblyExecutor"]
```

| Owner | Change |
| --- | --- |
| compilation/compiler.py | Use the new Shape base for general geometry and Shape3D for solid-only metadata and Split checks. Gather the same completed IR objects into ModelIR, without rebuilding a geometry tree. |
| ir/model.py, ir/component.py | Update geometry type checks, owner validation and serialization for A02/A03/A06. Keep exact material and occurrence chronology, parameter dependencies, drawing/configuration targets and result identities. |
| backend/core/contracts.py | Retain execute(model: ModelIR) -> Design. No frontend type or Builder import. |
| SolidCraftBackend.execute | Distinguish a completed SketchIR, admissible solid/assembly roots and currently unsupported standalone planar roots. A broader 2D base is not a new execution capability. |
| SketchTranslator / SketchExecutor | Use the common path representation and the derived entity geometry from A03. Map exact ordered operation references to generated sketch commands. No persistent second sketch history. |
| ExtrudeTranslator and section/sheet translators | Consume Shape2DIR/SketchIR and PathIR as permitted by the operation. Derive a CAD sketch for independent expressions where required. Share entity Move lowering with explicit sketch translation. |
| ShapeTranslator / SolidExecutor | Consume Shape3DIR and the renamed move producer; retain existing material plan, ResultKey and result ledger. Keep exact feature and Split identities. |
| AssemblyExecutor and placement planning | Consume the same ComponentIR and ordered placement actions; no change to physical occurrence semantics. |

Update each affected consumer as its corresponding implementation group changes, not at the end of the project. A10 checks the complete result and removes replaced modules and old class imports. Direct-IR backend tests remain independent of public constructors.

**Verification:** test_architecture.py:test_layer_dependencies, test_package_dependency_boundaries, test_engine_has_no_concrete_geometry_dependency; test_detached_multi_profile_cut.py:TEST-EXTRUDE-DETACHED-PLAN; test_sketch_dimension_binding.py, test_sketch_grid_binding.py, test_split_roles_contract.py, test_occurrence_pattern_binding.py. Retain the existing integration cases for extrusion, Revolve, Loft, sketch pattern, sheet metal and component assembly. Compare command arguments, measured geometry, parameter values, generated result identities and save/reopen behavior. Add an exact-object identity test from frontend to ModelIR and checks for retired types and imports.

### 5.4 Decisions and implementation dependencies

| Earlier question | Proposed decision |
| --- | --- |
| Body API ownership | Maintainer approved: Body maps to Shape3D. Rename the active Body API category and its eleven operation IDs to shape3d; keep Python behavior and verification traceability. |
| Old Shape/Shape2D imports | Move the implementation once, update callers and retire old internal paths. Do not keep ambiguous Shape aliases. Existing root modeling constructors are unchanged. |
| Shape2D storage and Sketch ownership | Shape2D is the concrete geometry handle. Sketch is a separate work area using temporary construction state. No additional planar handle class is required. |
| IR names | ShapeIR is the common geometry base; Shape2DIR and Shape3DIR are its domains. ProfileIR is retired; Entity2DIR replaces SketchEntityIR. SketchIR remains separate. |
| Operation contract names | OperationIR replaces AuthoredOperationIR as the common operand contract. Shape3DOperationIR replaces the former solid-specific OperationIR, consistent with the domain-first names SketchOperationIR and OccurrenceOperationIR. Keep primitive geometry separate from operations; retain the single expression object for explicit planar operations. |
| Workplane and relationships | Retain Plane, ConstructionPlaneIR, Reference, Face and the existing sketch dimension/constraint definitions. Preserve local XY geometry and associative support; no new Node or Workplane base is proposed. |
| Move history | Shared MoveIR contract; Move2DIR for standalone and sketch entities, Move3DIR for solid results. Preserve original sources and ordered moves. Retain PlacementIR for occurrence actions. |
| Sketch pattern order | One ordered operations collection; stable entity indices and exact operation references. Keep current associative seed behavior. |
| Paths | One PathIR with explicit closed state, one PathBuilder, one completed Path2D handle. Retain existing capability limits. |
| Operation references | LocalSourceIR and OperationReference for ordered local operations; keep Feature and OccurrencePattern where their meaning differs. |
| Builder | Typed construction functions, temporary SketchBuilder and PathBuilder where state is needed, existing authoring scope for Component. One atomic result commit; no duplicate model or registry. |
| Serialized IR | Use terminology consistent with the implemented concrete object model. Migrate affected tags, references and expected output together; do not introduce tags for abstract classes or rename unaffected semantic fields. No parallel legacy model or permanent forwarding classes. External consumers of changed output must be checked before release. |
| Context failures | Finish and register atomically; release temporary state and restore the previous context on failure. |

Review A01–A10 separately. The implementation sequence must respect the class and IR dependencies: A01/A02 first, A03 and A07's local reference contract together, A04/A05 with the agreed result and sketch ownership, A06 with its IR and backend consumers, then the remaining pattern/solid/component construction and A10 verification. A group that changes IR must include its required backend and test changes in the same implementation. No intermediate model with two authoritative histories is permitted.

A01 and A02 are approved implementation steps. A03–A10 remain proposals requiring review. The remaining evidence work is an exhaustive import and serialized-output consumer scan (including tests, API metadata, tooling and catalog), and verification of the proposed operation ordering and lowering against the existing runtime behavior. The inspected product paths and test references are not proof that every affected consumer has been identified.

## 6. Architecture consistency

The [software architecture](../architecture/software-architecture.md) describes the current implementation.

| Section | Design impact |
| --- | --- |
| [2.4 Sketch ownership](../architecture/software-architecture.md#24-sketch-ownership-current-implementation) | The current standalone Sketch class diagram remains accurate for S185. Update the diagram to show the common Shape hierarchy and separate Sketch work area when implemented. |
| [7.1 Cross-domain ownership comparison](../architecture/software-architecture.md#cross-domain-ownership-comparison) | Reuse existing IR operation/operand contracts; no competing operation graph. |
| [7.2 Frontend solid creation](../architecture/software-architecture.md#72-frontend-solid-creation-and-operation-ownership) | Keep existing shared extrusion and atomic material creation; adapt the concrete result to Shape3D. |
| [8. Source organization](../architecture/software-architecture.md#8-source-organization-improvement-program) | Source grouping follows shared geometry and operation ownership rather than a Sketch-only package. |

## 7. Acceptance and verification

| Technical criterion | Existing test reference and additional evidence |
| --- | --- |
| The compiler accepts 2D and 3D shapes through Shape, and Sketch separately. Solid-only operations reject 2D geometry and sketches. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_loader_accepts_sketch`; [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`, `TEST-EXTRUDE-SKETCH`. New targeted hierarchy and compiler assertions required. |
| Sketch entities keep their local identity and parameter dependencies. The active context is restored after failure. | [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`, `test_context_restored_on_error`; [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`. |
| Component scope and independent solid ownership are unchanged. | [test_component_authoring.py](../../../tests/unit/frontend/test_component_authoring.py): `test_component_direct_context`, `test_failed_scope_restores_root`, `test_invalid_component_context`. |
| Shared path construction preserves names, connectivity, closure, original parameters and completed path identity. | [test_path.py](../../../tests/unit/test_path.py): `test_equivalent_absolute_relative_and_polygon`, `test_symbolic_coincident_closure_preserves_exact_parameter_identity`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_open_chain_consumption_and_symbolic_identity`, `test_open_chain_must_finish_and_remain_open`. Add equivalence assertions for the shared path portion; explicit unfinished-chain root absence is not covered by the inspected case. |
| Frontend handles refer to the same IR definitions used by ModelIR. Sketch-owned entities have one current definition. | [test_profiles.py](../../../tests/unit/test_profiles.py): `test_independent_move_returns_new_value`, `test_boolean_is_not_contour_collection`; [test_sketch_context.py](../../../tests/unit/test_sketch_context.py): `test_sketch_collects_each_entity_once`. Add exact identity and no duplicate mutable slot checks, including active contour reads and registration failure. |
| Each authored Move retains its original source, displacement and order in IR, including moves inside a sketch. | [test_parameter_sketch_move.py](../../../tests/unit/test_parameter_sketch_move.py): `test_parametric_sketch_entity_move`, `test_independent_rectangle_move_retains_corner_dependency`. Add tests for two successive moves and pattern composition; compare resulting CAD commands and measured geometry. Existing assertions about flattened IR must be updated to test the new representation without losing geometry or parameter checks. |
| Independent and sketch-owned contour transformations retain their behavior. | [test_contour_transformations.py](../../../tests/unit/frontend/test_contour_transformations.py): `TEST-CMIRROR-OWNED-COPY`, `TEST-CMIRROR-STANDALONE`, `TEST-CMIRROR-INVALID-OWNER`. |
| Pattern quantities and exact sources remain correct in each domain. | [test_pattern_quantities.py](../../../tests/unit/ir/test_pattern_quantities.py): `test_original_inclusive_count_is_shared`, `test_signed_pitch_is_shared`, `test_symbolic_quantities_preserve_units_and_identity`; [test_generic_pattern_source.py](../../../tests/unit/frontend/test_generic_pattern_source.py): `TEST-SOLPAT-GENERIC-SOURCE`; [test_sketch_pattern_validation.py](../../../tests/unit/frontend/test_sketch_pattern_validation.py): `TEST-SKPAT-INVALID-OWNER`; [test_occurrence_pattern.py](../../../tests/unit/frontend/test_occurrence_pattern.py): `TEST-OCCURRENCE-PATTERN-INTENT`. |
| Profile selection retains owner and exact grid index. | [test_profile_selection.py](../../../tests/unit/test_profile_selection.py): `TEST-PROFSEL-GRID-INTENT`, `TEST-PROFSEL-FOREIGN-GRID`; [test_profile_selection_validation.py](../../../tests/unit/frontend/test_profile_selection_validation.py): `TEST-PROFSEL-INVALID-GRID`. |
| Solid creation retains original operands, root consumption and history. | [test_extrude.py](../../../tests/unit/frontend/test_extrude.py): `TEST-EXTRUDE-SOURCE`; [test_revolve.py](../../../tests/unit/test_revolve.py): `TEST-REVOLVE-INTENT`; [test_loft.py](../../../tests/unit/test_loft.py): `TEST-LOFT-INTENT`; [test_sheet_metal_frontend.py](../../../tests/unit/frontend/test_sheet_metal_frontend.py): `test_sheet_base_replaces_sketch_root`, `test_fold_line_consumes_exact_sketch_and_sheet_roots`. |
| OperationIR is the common operation contract; Shape3DOperationIR retains solid-specific semantics; primitive geometry does not inherit OperationIR. | Add A02 hierarchy, operand identity, traversal and history regression assertions across planar, solid, sketch and occurrence domains. Verify the retired operation name and solid-only uses of the general base are absent. |
| Common bases contain only shared contracts; retired paths and private scope imports are absent. | [test_architecture.py](../../../tests/static/test_architecture.py): `test_layer_dependencies`, `test_package_dependency_boundaries`; revise dependency inventory and add checks for the agreed source structure. |

Existing geometry regression references: [pattern and mirror](../../../tests/integration/forge/test_sketch_patterns_native.py), [sheet creation](../../../tests/integration/forge/test_sheet_metal_native.py), [Revolve](../../../tests/integration/forge/test_revolve_native.py), [Loft](../../../tests/integration/forge/test_loft_native.py). These are baseline test references, not results from an implementation of this Change.

Section 5.3 specifies the implementation steps and records the A02 source-verification checkpoint. Section 5.4 records the decisions and remaining verification work. Draft evidence does not establish permanent qualification.

### A01 continuation — 2026-12-19

Change 0456 was integrated separately into DEV through PR #1135 at `44d1f9093d6591bb5ed4a2baac517a849f0960ec`. The two changes have no overlapping file edits. The updated A01 issue branch preserves its existing commits and includes this exact DEV revision. No A02–A10 implementation is included.

The original Draft run [50487520675](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520675) stopped at the retired-import architecture check. The material authoring tests still imported the deleted 3D Shape module and expected the old concrete class. Update both imports and the concrete type assertion to Shape3D. Keep all existing material, atomic registration and operand assertions. The architecture check now reports every remaining retired import in one result instead of stopping at the first file. The actual rerun must confirm that no old paths remain.

The new software run must finish before the independent module and Pages runs start. Review all separate run results and durations before A01 acceptance. The previous website failure was addressed by Change 0456; confirm the A01 candidate renders successfully.

Draft [50501316663](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50501316663) passed lint, format, version checks and typing, then found two remaining retired imports in one architecture-check result. The source-only integration test now checks the new Shape3D export and common Shape base, preserving operand identity assertions. The joint-cut rollback test patches the actual Shape3D registration function. No product implementation or IR changes are needed for these corrections. The failed software run did not start module or Pages verification.

Draft [50507551388](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50507551388) passed lint, format, version checks and typing. The exact module inventory still listed the deleted creation.py and its three dependency entries. Remove those entries; retain the exhaustive module inventory and retired-module check. The next run must confirm the complete A01 software checks. The agreed Body API migration remains open; it may be staged separately if the maintainer agrees. Do not extend A01 into implementation of A02–A10.
