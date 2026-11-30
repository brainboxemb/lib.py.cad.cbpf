# Shape, IR and backend — three use cases

Status: PROPOSED — architecture review #33, 2026-11-30.
This document is design pseudocode, not implemented API or runtime evidence.
Baseline: qualified dev f13926b. The use-case numbers below are design
increments, not a renumbering of the existing step0001–step0004 snapshots.

## 1. Scope and responsibilities

Start with the three concrete modeling cases and no assembly, configuration,
feature-history or topology framework. Build each case through the entire
chain before expanding the design.

~~~text
Public modeling contract (api/modeling/)
                 |
             Python API
                 |
       Frontend Shape object
                 |
          Shape.to_ir()
                 |
        Neutral geometry IR
                 |
            Forge Engine
                 |
           Backend adapter
                 |
              CAD runtime
~~~

The API contract describes public syntax and meaning. The frontend gives
the user a programmable Shape with common geometric operations. The IR
describes the intended geometry, relationships and placement, independent
of native commands. Forge manages execution. The adapter chooses actual
commands and consumes returned identities. The public API specification
is not a runtime dependency.

Keep one representation of model intent. Do not construct a second
parallel frontend tree and then copy it into IR. In this proposal a Shape
holds an immutable ShapeIR value; methods return new Shapes and to_ir()
returns that value. Constructing the value during a frontend call does
not execute a backend. The existing engine may wrap the root into its
internal ModelIR envelope at the boundary; no public Model object.

## 2. Use case 1 — one Shape

### Modeling code

~~~python
from forge import Box

model = Box(10, 10, 5)
~~~

### Minimal frontend and IR pseudocode

~~~python
# IR: neutral data, not a backend command
@dataclass(frozen=True)
class BoxIR:
    length: float
    width: float
    height: float

@dataclass(frozen=True)
class ShapeIR:
    geometry: BoxIR

# Frontend: one common object with modeling methods
class Shape:
    def __init__(self, intent: ShapeIR):
        self._intent = intent

    def to_ir(self) -> ShapeIR:
        return self._intent

class Box(Shape):
    def __init__(self, length, width, height):
        super().__init__(ShapeIR(BoxIR(length, width, height)))
~~~

Pseudocode omits validation already required for positive finite dimensions.
Box can remain the existing frontend constructor/class; a factory is an
alternative, not a reason to change the public API.

### IR example

~~~yaml
geometry:
  type: box
  length: 10
  width: 10
  height: 5
~~~

### Backend translation

~~~text
execute(shape_ir):
    assert shape_ir.geometry is BoxIR
    corner = (-length/2, -width/2, -height/2)
    return native_create_box(dimensions, corner)
~~~

The native adapter receives the neutral definition, not the frontend object.
The actual SolidCraft command is selected in the adapter; native identity
comes from its response. The expected closed body has bounds
[-5,-5,-2.5] to [5,5,2.5] and volume 500 mm³. Stub verifies its
execution contract, not geometry.

## 3. Use case 2 — one placed Shape

### Modeling code

~~~python
from forge import Box

original = Box(10, 10, 5)
model = original.move(x=3, y=-2, z=6.5)
~~~

### Extend the existing types, not the hierarchy

~~~python
@dataclass(frozen=True)
class ShapeIR:
    geometry: BoxIR
    position: tuple[float, float, float] = (0, 0, 0)

class Shape:
    # Same constructor and to_ir as use case 1

    def move(self, x=0, y=0, z=0):
        delta = (x, y, z)
        position = add_vectors(self._intent.position, delta)
        return Shape(replace(self._intent, position=position))
~~~

Here position is a property of any Shape, rather than a new subclass for
each geometry or transformation. add_vectors is pseudocode for three
coordinate additions, not a proposed helper framework. Relative offsets
must be finite. Moving the original never mutates it. Repeated geometric
moves accumulate in the local coordinate system; do not treat these as
explicit authored native history features.

### IR example

~~~yaml
geometry:
  type: box
  length: 10
  width: 10
  height: 5
position: [3, -2, 6.5]
~~~

### Backend translation

~~~text
execute(shape_ir):
    center = shape_ir.position
    corner = center - half_dimensions
    return native_create_box(dimensions, corner)
~~~

A backend that requires a separate move may instead create at the origin
and move the observed native body. Both realizations must produce bounds
[-2,-7,4] to [8,3,9], one closed body, volume 500 mm³. This is placement,
not a promise to produce a separate Move history feature.

Test zero, negative and fractional offsets, repeated moves, and an
unchanged original. Verify the same neutral IR independently of backend.
No RotationIR, TranslationShape, PlacementManager or anchor API is needed
for this use case. Absolute at() and anchors are separate later API reviews.

## 4. Use case 3 — two related Shapes, joined geometry

### Modeling code

~~~python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
~~~

Existing production Forge and the accepted DEV API define + and | as
Boolean union, not a group of independent bodies. Preserve that meaning.

### Minimal IR extension

~~~python
@dataclass(frozen=True)
class BooleanIR:
    operation: Literal["union"]
    left: ShapeIR
    right: ShapeIR

@dataclass(frozen=True)
class ShapeIR:
    geometry: BoxIR | BooleanIR
    position: tuple[float, float, float] = (0, 0, 0)

class Shape:
    # Same constructor, to_ir and move as use case 2

    def __add__(self, other):
        return Shape(ShapeIR(BooleanIR(
            "union", self.to_ir(), other.to_ir()
        )))

    def __or__(self, other):
        return self + other
~~~

Forward type references are implicit in this pseudocode. The spelling
union versus existing join in serialized IR is not yet a migration
decision; the example uses the geometric term union consistently.
No generic GeometryIR base class is necessary for only two payload types.
The same Shape can be moved before or after a union. The root holds both
operand definitions with their positions. The expression retains
relationship, nesting and operand order without a central mutable registry.

### IR example

~~~yaml
geometry:
  type: boolean
  operation: union
  left:
    geometry:
      type: box
      length: 10
      width: 10
      height: 5
    position: [0, 0, 0]
  right:
    geometry:
      type: box
      length: 20
      width: 20
      height: 8
    position: [0, 0, 6.5]
position: [0, 0, 0]
~~~

### Backend translation

~~~text
execute(shape, parent_position = (0, 0, 0)):
    position = parent_position + shape.position
    if shape.geometry is BoxIR:
        return native_create_box(dimensions, position - half_dimensions)
    if shape.geometry is BooleanIR:
        left = execute(shape.geometry.left, position)
        right = execute(shape.geometry.right, position)
        return native_union(left, right)
    report unsupported geometry
~~~

This is a neutral lowering algorithm, not proposed SolidCraft command
names. Each operand execution returns actual backend identity. Pass
these identities to the union and return the observed result. Do not
predict body names or retain native handles in ShapeIR. Both operands
belong to the same execution context. For this simple value-based CSG
case, reusing a Shape value as an operand means independent geometry
materialization; sharing a native mutable body or caching it implicitly
would change semantics. Explicit feature reuse is a later case.

The resulting body must be closed, have bounds [-10,-10,-2.5] to
[10,10,10.5] and volume 3700 mm³. The lower top and upper bottom touch
at Z=2.5. Also qualify an overlapping, non-contained pair to avoid
testing only a kernel's contact behavior. Test a translated union and
nested union to verify the parent position is applied exactly once.
Report failures instead of silently returning two unjoined bodies.

## 5. Is Shape + Shape a Component?

There are three different meanings of composition:

| Concept | Meaning | Needed now? |
| --- | --- | --- |
| Composite Shape | An expression whose geometry depends on child Shapes | Yes; BooleanIR carries left and right |
| Body | Actual realized solid geometry / native result identity | Yes; backend execution result |
| Component | A reusable definition with ownership of one or more bodies and its own local frame | Not yet; a separate use case must justify it |

A union is already a composite Shape; its operands are related, not
independent top-level objects. It need not become a new public Component
class. The adapter may need a default native component to create bodies
in, but that is a backend implementation detail for these cases, not a
reason to add a frontend Component wrapper.

When a user must retain two independent bodies as a single reusable part,
or instantiate that part twice with different placement, a Component
definition and occurrence semantics become meaningful. At that time
review explicit component creation and local frame ownership using a
new use case. Do not overload union to mean component grouping. An
alternative is a private component root for all authored Shapes; it
adds no observable capability here and is not recommended now.

## 6. What the IR should and should not say

The proposed IR is a desired geometry definition. A Box at position X
does not intrinsically say CreateBox followed by MoveBox. Those are
possible native implementations of the same intent. A Boolean geometry
definition does preserve its dependency on both operands. That is
sufficient to lower these three cases.

A later feature-history use case may require an explicit ordered
Transform feature with an identity, parameter dependency and suppression.
Flattening such a feature into a position would lose required history.
Do not collapse authored history when it becomes part of the public
contract. Conversely, do not introduce a full feature-history IR now
just to represent a relative geometric placement.

For this proposal the chosen alternative is common immutable ShapeIR
plus geometry payload and optional position. The existing S4 alternative
(BoxIR, TranslationIR and BooleanIR as ShapeIR subclasses, matching
frontend subclasses) preserves order but creates two inconsistent
hierarchies. A flat generic command list would preserve ordering but
would conflate neutral geometry, feature history and backend realization.
Neither alternative is selected for the initial three cases.

## 7. Review and acceptance sequence

| Design increment | Public proof | IR proof | Backend proof |
| --- | --- | --- | --- |
| UC1 | Box | Centered geometry, validated dimensions | Actual closed box, bounds and volume |
| UC2 | Box.move | Position property, immutable original | Actual placed box, unchanged volume |
| UC3 | A + B / A \| B | Ordered children, placement composition | Native identity, one closed union, bounds and volume |

For each case: review the API contract, follow frontend code top-down,
inspect the exact neutral IR, then review the backend lowering and
observed native evidence. Stub evidence stays labeled simulated.
Do not introduce a fourth use case until the third has a reviewed
end-to-end proof.

Open decisions for maintainer review:
- Is geometric placement a common ShapeIR position property for UC2,
  with explicit history features deferred?
- Is composite Shape sufficient for UC3, with Component/occurrence
  ownership deferred to an independent use case?
- How should the existing step snapshots evolve? This proposal does
  not authorize rewriting accepted snapshots or changing their numbering.
  Plan the migration after the design decision; retain verified regressions.

REQ-001/002/003, REQ-006/008, REQ-010/011 and REQ-024 are directly
affected. REQ-009/014/016 are deliberately deferred, not discarded.
