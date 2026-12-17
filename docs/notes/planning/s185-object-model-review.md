# S185 — Object model and semantic topology review

**Status:** design for maintainer review, not accepted architecture or
implementation. 2026-12-17. Refs #947, #948, #1106, #968, #972, #1128,
Change 0454. Reviewed accepted DEV ca889fd3 (S184 plus review) and exact
S185 product candidate b403808e. The candidate's four positive geometry
cases passed run 50005616687; that evidence does not establish a shared
object model. The purpose of this correction is to remove competing
ownership decisions before extending feature coverage.

## 1. Existing object model — verified relationships

The public Shape is a handle around an immutable ShapeIR definition.
It is not the material body stored in the CAD engine. ShapeIR contains
one concrete geometry intent, represented by a union, not an actual
common Geometry base class. Most receiver operations already expose
Lineage through SourceOperationIR or their own implementation.
ExtrudeIR, RevolveIR and LoftIR do not share an actual profile-source
interface. These are the relationships in the source, not a desired
hierarchy presented as existing implementation.

~~~mermaid
classDiagram
direction TB
class ModelIR
class ComponentIR
class OccurrenceIR
class Shape
class ShapeIR
class SketchIR
class ContourIR
class ExtrudeIR
class RevolveIR
class LoftIR
class AuthoredOriginIR
class SourceOperationIR
class BooleanIR
class EdgeModifierIR
class BodyPatternIR
class LineageProvider {
  <<protocol>>
  lineage()
}
class Lineage {
  receiver
  tools
  relation
  continuity
  use
}
class Edges
class SegmentReference
class VertexReference

ModelIR "1" o-- "0..*" ComponentIR : objects
ModelIR "1" o-- "0..*" ShapeIR : objects
ComponentIR "1" o-- "0..*" ShapeIR : local objects
ComponentIR "1" o-- "0..*" OccurrenceIR : local objects
OccurrenceIR --> ComponentIR : source definition, possibly via occurrence
Shape --> "1" ShapeIR : immutable intent
ShapeIR --> ExtrudeIR : geometry alternative
ShapeIR --> RevolveIR : geometry alternative
ShapeIR --> LoftIR : geometry alternative
ShapeIR --> EdgeModifierIR : geometry alternative
ShapeIR --> BooleanIR : geometry alternative
ShapeIR --> BodyPatternIR : geometry alternative
ExtrudeIR --> SketchIR : source alternative
RevolveIR --> SketchIR : source
LoftIR --> "2" SketchIR : ordered sections
SketchIR o-- "0..*" ContourIR : entities
AuthoredOriginIR <|-- SourceOperationIR
AuthoredOriginIR <|-- BooleanIR
SourceOperationIR <|-- EdgeModifierIR
SourceOperationIR <|-- BodyPatternIR
AuthoredOriginIR ..|> LineageProvider
LineageProvider ..> Lineage : returns
Lineage --> ShapeIR : receiver and tools
EdgeModifierIR --> Edges : selection
VertexReference --> ContourIR : source identity
SegmentReference --> ContourIR : source identity
~~~

ModelIR also accepts other OwnerObject variants: standalone SketchIR
and ProfileIR, occurrence patterns, placements and joints. ComponentIR
owns local ordered objects, including child components and placement
actions. An OccurrenceIR can reference another occurrence as its source;
definition_of resolves the shared definition. Assembly is a frontend
Component subclass, not a Boolean shape or a separate AssemblyIR.
A component definition has an implicit initial identity occurrence;
do not invent a second explicit occurrence for it. The diagram omits
presentation, drawing, scalar-expression and other peripheral classes
because the review is about topology ownership.

## 2. Concrete object diagram — one example

For a revolved stepped annulus, the actual immutable authored graph
contains one ShapeIR per operation result. The following instance names
are illustrative labels, not new runtime objects or public methods.
A separate cutter is a tool, not the receiver or the reference origin.

~~~mermaid
flowchart TB
  root["final : ShapeIR"]
  ch["bevel : EdgeModifierIR<br/>kind = chamfer"]
  sel["outer : Edges<br/>kind = between<br/>names = bottom, stem"]
  pre["patterned : ShapeIR"]
  pat["repeat : BodyPatternIR<br/>has_feature_source = true"]
  cut["drilled : ShapeIR"]
  h["hole : HoleIR"]
  blank["blank : ShapeIR"]
  rev["turn : RevolveIR<br/>angle = 360"]
  sk["radial : SketchIR"]
  ct["section : ContourIR"]
  a["bottom : segment"]
  b["stem : segment"]
  v["shared theoretical vertex"]
  root -->|geometry| ch
  ch -->|edges| sel
  ch -->|source| pre
  pre -->|geometry| pat
  pat -->|source| cut
  cut -->|geometry| h
  h -->|source| blank
  blank -->|geometry| rev
  rev -->|source| sk
  sk -->|entities| ct
  ct --> a
  ct --> b
  a --- v
  b --- v
~~~

The example omits a preceding fillet for readability. Each receiver
operation links to the previous immutable snapshot. The final body is
one physical material result, not five coexisting bodies. A separate
body copy is a different result and must not silently use the first
body's observed edge identity. A linked component occurrence shares
the definition but has its own occurrence path and placement.

The same selector on an extruded contour requests the edge generated
by the same logical vertex. Its physical geometry differs. The object
model should not force the caller to choose a different selector or
make the consumer decide whether the producer was a revolve.

## 3. Where the existing design breaks down

~~~mermaid
flowchart LR
  sh["Shape.vertices / segments<br/>and _normalize_edges"]
  fr["frontend/provenance.py<br/>contours()"]
  ir["ShapeIR + Lineage"]
  ne["named_edges.py<br/>_material_contour()"]
  tr["modifiers.py<br/>_named_origin()"]
  plan["PlannedCommand<br/>extrusion / revolution / loft"]
  solid["SolidExecutor"]
  topo["TopologyExecutor<br/>NamedPick / ObservedPick"]
  bind["EdgeModifierCommand"]
  sh --> fr
  fr -->|"walk 1"| ir
  ne -->|"walk 2"| ir
  tr -->|"walk 3: command history"| plan
  ne --> tr
  plan --> solid
  solid --> topo
  topo --> bind
~~~

| Actual owner | Existing behavior and defect |
| --- | --- |
| frontend/provenance.py: contours | Uses lineage_of, then independently lists relation and concrete operation classes. Exposes authored contour definitions through copy/mirror even where no exact evaluated topology binding is established. Candidate adds RevolveIR and an extra pattern exception. |
| Shape._normalize_edges | Verifies exact source identity/index for an explicit VertexReference or SegmentReference, expands names, then replaces references with strings. The backend must resolve source membership again. Names alone cannot safely distinguish repeated section names in Loft. |
| named_edges._material_contour | Independently walks concrete Boolean, Hole, transform and modifier classes, then selects ExtrudeIR. Candidate adds RevolveIR and conditionally allows a feature pattern only for revolve. |
| modifiers._named_origin | Walks planned commands, recognizes root extrusion/revolution, reclassifies permitted receiver operations and gathers rigid transforms. The command walk is not a substitute for the authoritative authored relationship. |
| SolidExecutor | Has producer-specific command creation, which is legitimate, but named observation currently passes one source sketch ID and one curve binding dictionary. Loft creates two sections and discards their named bindings. |
| NamedPick | Holds extrusion lower/upper extents and now optional axis fields. The common selection request is coupled to the particular geometry mapping. A third family will require more optional fields unless the distinction is made explicit. |
| TopologyExecutor / BodyExecution | Existing exact observed-edge binding, result roles and owner-local material identity are valuable shared owners. Do not duplicate them. |

The S185 candidate improves functional support but extends the first
three decision sites. A passing feature test does not make that an
acceptable OO correction. The original audit #1106 called for shared
profile/guide concepts but did not trace the full producer-to-consumer
selection contract. This is a missed audit finding.

## 4. Revised proposed object model — Shape and Operation first

The maintainer expects general Shape and composite-shape objects,
general Operation objects, and collections of participating objects
and applied operations. A shape should know which operations have
been applied to it. This supersedes the earlier interface-first
proposal: do not introduce separate profile-origin and history
abstractions before establishing the core object relationships.

### 4.1 Domain objects

The following is a proposed conceptual class diagram. Names are
design vocabulary, not approved additions to the public API.

~~~mermaid
classDiagram
direction TB
class Shape {
  producer
  outputRole
  operations()
}
class CompositeShape {
  prior shapes and operations
}
class Operation {
  operands
  outputRoles
  relation
}
class OperationCollection {
  ordered()
  byName()
}
class OperandCollection {
  byRole()
}
class OperandReference {
  role
  object
}
class ShapeCollection {
  members
}
class Component
class Sketch
class Profile
class Create
class Extrude
class Revolve
class Loft
class Boolean
class Hole
class Fillet
class Chamfer
class Pattern

Shape <|-- CompositeShape
Shape --> "1" Operation : produced by
Shape ..> OperationCollection : derived applied history
OperationCollection --> "0..*" Operation : exact ordered references
Operation *-- "1" OperandCollection
OperandCollection *-- "0..*" OperandReference
OperandReference --> Shape : receiver or tool
OperandReference --> Sketch : profile or guide
OperandReference --> Profile : planar source
Operation <|-- Create
Operation <|-- Extrude
Operation <|-- Revolve
Operation <|-- Loft
Operation <|-- Boolean
Operation <|-- Hole
Operation <|-- Fillet
Operation <|-- Chamfer
Operation <|-- Pattern
ShapeCollection o-- "0..*" Shape : independent result roles
Component o-- "0..*" Shape : local bodies
~~~

A Shape represents a geometric result. A CompositeShape is a
Shape whose definition is composed from other authored objects and
operations; it is substitutable for Shape when it has one material
result. It is not a second API for fillets, patterns or references.
It need not become a separate runtime class if the existing ShapeIR
can represent the same distinction through composition. A collection
of independent material results (such as both sides of a split)
is a different concept. Do not equate that collection with one
Boolean-combined solid or a Component/Assembly. The proposed
ShapeCollection makes the cardinality distinction explicit.

Operation is the common authored contract for a modeling action,
including creation without a prior receiver. A primitive definition
can implement the creation contract directly; there is no need to
wrap each BoxIR in a duplicate creation object. Specialized operations
retain typed parameters and validation. They do not inherit all other
operations' parameters or contain a SolidCraft command.

An operation has an ordered collection of exact participating objects,
with explicit roles. A receiver, subtractive tool, profile section,
guide, reference plane and repeated earlier operation are not
interchangeable merely because they are all dependencies. The
collection is a uniform view of existing typed fields, not another
mutable copy of those fields. Output roles describe the authored
result cardinality; they are not observed CAD body handles.

| Operation | Participating objects | Output intent |
| --- | --- | --- |
| Box creation | No geometry operands | One shape |
| Extrude | Profile or Sketch; optional termination references | One shape or exact applied receiver |
| Revolve | Sketch and axis reference | One shape or exact applied receiver |
| Loft | Ordered section sketches | One shape or exact applied receiver |
| Cut | Receiver and tool | Same receiver result if supported |
| Hole | Receiver, placement reference where applicable | Same receiver result |
| Fillet / Chamfer | Receiver and edge selection | Same receiver result |
| Feature pattern | Receiver and exact earlier operation(s) | Same receiver result |
| Whole-body pattern | Source shape | Authored member/result roles |
| Split | Receiver and plane | Distinct selected or complete output roles |
| Sweep / Pipe / Coil | Typed section, guide or helix inputs as applicable | Authored shape result |

Operation-specific validation remains necessary. The generic contract
does not make every combination a qualified backend feature.

### 4.2 Concrete object relationships

~~~mermaid
flowchart TB
  s3["finished : Shape<br/>producer = bevel"]
  o3["bevel : Chamfer<br/>edges = between(bottom, stem)"]
  s2["drilled : Shape<br/>producer = drill"]
  o2["drill : Hole"]
  s1["blank : Shape<br/>producer = turn"]
  o1["turn : Revolve"]
  sk["radial : Sketch"]
  ops["finished.operations<br/>turn, drill, bevel"]
  s3 --> o3
  o3 -->|receiver| s2
  s2 --> o2
  o2 -->|receiver| s1
  s1 --> o1
  o1 -->|profile| sk
  s3 -. derived view .-> ops
  ops -. references .-> o1
  ops -. references .-> o2
  ops -. references .-> o3
~~~

The finished shape knows its producer and can expose the ordered
operations applied to its material lineage. There is one authoritative
operation graph: each result references the operation that produced
it, and that operation references its exact operands. The collection
is a read-only view over those original operation objects, not a
second independent timeline. The preceding immutable shape still
describes its own state before the next operation. Do not mutate it to
insert future operations; that would invalidate existing references and
shared definitions. Reverse consumer lookup, if needed, belongs to the
existing model/owner scope and must not create recursive ownership.

Distinguish applied receiver history from complete dependency order.
For stock minus an independently extruded cutter, the cut belongs to
the stock's applied history. The cutter's creation belongs to the
dependency graph, not the stock's applied-operation collection. For a
multi-target cut the same operation can produce multiple exact roles.
An operation must not be duplicated just to place it in several
result views. A copy starts a new material result identity; its source
dependency does not make the old result's observed edges its own.
Linked component occurrences share a definition and remain distinct
placements, not cloned material operation histories.

### 4.3 Reconcile with existing implementation

Do not build a parallel domain model beside CBPF.

| Proposed responsibility | Existing code and change |
| --- | --- |
| Shape / CompositeShape | Shape already owns immutable ShapeIR; use that representation and distinguish single/material-set roles rather than introduce redundant wrappers. |
| General Operation | Existing geometry IR classes describe operations but are a concrete union in ShapeIR. AuthoredOriginIR and SourceOperationIR already implement parts of the common relationship. Extend/reconcile the existing neutral contract; do not make a parallel Operation class per feature. |
| OperandCollection | Lineage.receiver/tools/source_keys captures some inputs, but not creation profiles, ordered Loft sections or all joint-cut targets. Supply a uniform role-aware view over the typed fields of the actual operation. |
| OperationCollection | receiver_history, operation_matches, operation_offsets and resolve_operation_refs already walk/select exact snapshots. Unify their traversal and expose a shared ordered read-only view. Do not copy the history into ShapeIR. |
| Applying an operation | frontend.operations.Operand and Application already prepare material operations and atomic registration; _apply_operand still rechecks BooleanIR vs SourceOperationIR and _edge_modifier separately creates a Shape. Converge application and receiver verification on the common operation relationship where semantics match. |
| ShapeCollection and roles | ResultRef, ResultKey and BodyExecution already preserve output roles and cardinality. Reuse these semantics; no second material ledger or implicit Boolean join. |
| Topology binding | Existing TopologyExecutor and planned-result identity remain authoritative. They consume the resolved operation/source, not a producer-type list repeated at each layer. |

The existing LineageProvider contract is valuable, but receiver history
alone cannot describe all creation operands or multi-result roles.
The actual defect is the absence of one coherent operation model
used by authoring, history lookup, planning and selection. Avoid
simply adding a ProfileSourceProvider while leaving the operation
lists and history decisions fragmented.

### 4.4 Consequence for semantic selection

A selection has an exact owner and an authored source role. A Shape
resolves the selected original operation or profile through its
operation collection. The originating operation supplies its own
geometric interpretation; the adapter binds the evaluated result.

For Edges.between("bottom", "stem"), an extrusion and a full revolve
can share the same logical source vertex. The corresponding physical
edge is a line or a circle. Only the geometry mapping differs.
A later Fillet or Chamfer must not care which producer created the
body. Draft and sheet consumers have genuine face or sheet-side
requirements, but must not duplicate source ownership logic.

The adapter must not infer edge survival from material continuity.
It must observe exact source identity, adjacency and current geometry,
apply the qualified transformations and reject missing, ambiguous or
destroyed boundaries. The same operation may map several authored
source roles, including two ordered Loft sections. A bare name
repeated across sections is ambiguous until a meaningful selection
contract identifies the intended role. No new public syntax is
approved here.

Do not turn Operation into an engine-facing god class. Geometry-
specific lowering belongs in the corresponding existing adapter
owner; TopologyExecutor performs common observation and binding.
PlanContext maps an already resolved authored origin to an exact
realized command/result role. It must not recreate consumed bodies
or assume one global id(ShapeIR)-to-command mapping across repeated
realizations. Retain the existing result and feature-span ownership.

### 4.5 Acceptance principle

One new operation family should implement its own neutral operand and
output semantics and its backend geometry mapping. It should not
require adding its concrete type to Shape history, frontend provenance,
modifier origin lookup and every edge consumer.

Before more feature patches, demonstrate that Extrude, Revolve and
Loft expose the same core operation/source model (including ordered
sections), that named operations can be found through the same
collection, and that a real composed Shape retains exact receiver
history across a hole, pattern, modifier and transform. Preserve
the distinction between independent copies/sets and same-receiver
operations. Existing positive geometry tests are retained, and
unsupported evaluated mappings remain explicit.

This is a design proposal requiring review of the core object model.
The current public fluent syntax, immutable authored result graph and
backend boundary should remain compatible. The proposed class names
and collections are not a request to expose additional public APIs.
No new solver, global registry, broad geometry inheritance tree or
second operation graph.

## 5. Cross-operation reconciliation

This is a source-level correction to the original audit, not a claim
that every combination is qualified. Source: DEV ca889fd3, candidate
b403808e, API geometry/edges, current frontend provenance and adapter
named-edge functions, existing qualification test inventory.

| Producer or history | Existing evidence | Required design treatment / current boundary |
| --- | --- | --- |
| Extrude, simple finite named contour | Existing vertex/segment/adjacent picks and saved edits | Common profile origin; preserve all positive and negative witnesses. |
| Extrude, S183 signed/reference/open extents and selected or patterned profiles | Extents and selected regions individually accepted; named_edges excludes extended extents and selected/patterned sketches | Numeric finite bounds may share mapping; actual reference extent requires observed cap binding; open cut has no independent new material cap contract. Do not infer named support from extrusion qualification. |
| Revolve, full contour | Four S185 candidate selectors pass on stepped annulus and one repeated hole | Common source, history and consumer; circular mapping only is producer-specific; actual Star Knob still unverified. |
| Revolve, partial/symmetric | Existing revolve geometry; named candidate excludes angle not fixed 360 and symmetric | Arc and start/end section roles differ from full circle; missing geometry support is explicit, not same as an inapplicable extrusion-cap selector. |
| Loft, two ordered profiles | Saved loft dimensions; no named contour origin in current frontend/backend | Ordered source addresses and correspondence; no new public ambiguity rule without review. |
| Sheet base, flange, hem, fold | Existing straight blank segment/skin selection and named sheet history | Shared authored source; qualified sheet skin mapping remains distinct. |
| Hole and direct named sketch cut | Named operation and saved top-rim cases, including surviving original after pattern | Operation-origin selection is not original profile selection; share ownership and binding, preserve explicit operation roles. |
| Fillet, Chamfer | Common modifier command; bounded named operation/profile adjacency | Share request and identity path; generated faces and surviving original edges are different provenance roles. |
| Draft | Named planar profile flanks, cardinal faces | Same source contract; planar face requirement is consumer capability. |
| Shell | Existing outer/rim face-pair selection | Derived surfaces; no automatic original-profile equivalence. |
| Boolean Cut | Existing surviving original contour tests | Same receiver candidate; exact removed/split boundary refusal. |
| Boolean Join/Intersect | Separate named join-operand pair tests; bounded scope | Multiple origins/consumption; keep exact operand role and existing join owner. |
| Feature pattern/mirror | Existing operation rim tests, S185 patterned hole witness | Use same-receiver lineage; rebind surviving original, never select all copies implicitly. |
| Body copy/mirror/pattern, split | Independent material identities and output roles | Definition discovery differs from evaluated selection. Never alias original observed body identity. |
| Move/Rotate/Scale | Existing rigid-history and restricted-scale tests | Ordered transforms once; unqualified mappings remain explicit. |
| Component/Occurrence | Exact definition, placement and occurrence path ownership | No cross-definition or cross-occurrence reference leak. |
| Sweep/Pipe/Coil (S186) | Direct engine research only | Use same source/consumer and observation contracts; only genuine boundary geometry and role mappings differ. No solver dependency. |

Inapplicable means a role does not exist (e.g. extrusion end caps on a
complete revolve, an axis vertex generating a ring). Unimplemented
means a meaningful role has no current qualified mapping (e.g. a
named edge of a loft section). Unknown/engine-limited requires direct
evidence. Do not label all three as simply unsupported.

## 6. Implementation and acceptance within S185

1. Preserve exact working candidate and all original tests. Replace
   the competing original-profile history decisions with one neutral
   source/path contract; keep copy definition discovery and binding
   restrictions explicit. Verify original extrude and revolve share
   the same resolution before extending geometry.
2. Connect existing producer plans and the existing observer using
   source addresses and a typed boundary mapping. Remove generic
   pick assumptions about extrusion extents and revolve axis. Do not
   add a parallel selector registry or duplicate execution ledger.
   Inspect actual removed branches and new responsibility owners.
3. Prove common contract in existing test layers: original contour
   source through cuts, holes, modifiers, rigid transforms, and
   same-receiver repeat; foreign equal-valued geometry, ambiguous
   sections, boundary identities, wrong owner, missing/destroyed
   edge, and axis degeneracy. Include positive Extrude and Revolve
   plus a Loft source-address witness; geometry qualification of
   every meaningful role is a separate explicit decision.
4. Retain four successful S185 geometry cases and add the actual
   standard Star Knob composition (six cut reliefs, lower edge
   fillet/chamfer and S184 drill point) with independent volume and
   saved edits. Check actual catalog source, not just a synthetic
   annulus. Add meaningful cross-family cases where the same
   contract was previously inconsistent. No catalog dependency
   promotion is inferred from this library witness.
5. Before Ready, compare actual code against the original duplicate
   decision sites, record residual capability boundaries, run full
   qualification and record this missed audit finding and rework in
   the existing efficiency section. Use existing static and test
   owners; no new CI gate.

The common Shape/Operation model, role-aware operand collection and
single authoritative operation history are the immediate acceptance
conditions. This does not authorize implementation of
unreviewed new public Loft/Sweep selector syntax or claim that all
possible geometry and history combinations are already established.
S185 remains Draft until the shared implementation and tests exist.

## 7. Source anchors

- [Shape and normalization](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/frontend/bodies/shape.py)
- [ShapeIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/ir/shape.py)
- [Existing lineage contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/ir/operations/history.py)
- [Component and occurrence ownership](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/ir/component.py)
- [Frontend provenance](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/frontend/provenance.py)
- [Named-edge planner and observer](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/backend/solidcraft/named_edges.py)
- [Modifier lowering](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/backend/solidcraft/translators/modifiers.py)
- [PlannedCommand and PlanContext](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/backend/solidcraft/translators/plan.py)
- [Solid executor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b403808e90766d6f23760dc5cf4c9a06fc87e9d9/src/cbpf/backend/solidcraft/executors/solid.py)
- [Original audit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/71216210cf6db52f4c117e7ad00c58a73ecfb252/docs/notes/research/solidcraft-input-matrix-reconciliation-s178.md)
