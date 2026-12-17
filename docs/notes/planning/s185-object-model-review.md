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

## 4. Proposed object model — minimum shared contracts

Keep Shape, ShapeIR, Edges, ComponentIR, OccurrenceIR, LineageProvider,
the current planning owner, TopologyExecutor and BodyExecution.
Use composition and structural protocols where behaviors are genuinely
shared, not an artificial inheritance tree for every CAD command.
The following names ProfileSourceProvider, ProfileOrigin and
BoundaryMapping describe proposed **internal** contracts, not actual
classes in the current repository. Final naming is subject to review.

~~~mermaid
classDiagram
direction TB
class Shape
class ShapeIR
class Edges
class EdgeModifierIR
class LineageProvider {
  <<existing protocol>>
  lineage()
}
class ProfileSourceProvider {
  <<proposed protocol>>
  profile_sources()
}
class ExtrudeIR
class RevolveIR
class LoftIR
class SheetBaseIR
class ProfileOrigin {
  <<proposed value>>
  source result snapshot
  exact profile addresses
  ordered receiver path
}
class BoundaryMapping {
  <<proposed adapter contract>>
  plan_boundary()
  observe_boundary()
}
class ExtrudePlan
class RevolvePlan
class LoftPlan
class PlannedCommand
class TopologyExecutor
class BodyExecution

Shape --> ShapeIR : intent
EdgeModifierIR --> ShapeIR : exact receiver
EdgeModifierIR --> Edges : selection
EdgeModifierIR ..|> LineageProvider
ShapeIR ..> LineageProvider : existing relationship
ShapeIR ..> ProfileSourceProvider : source capability
ExtrudeIR ..|> ProfileSourceProvider
RevolveIR ..|> ProfileSourceProvider
LoftIR ..|> ProfileSourceProvider
SheetBaseIR ..|> ProfileSourceProvider
ProfileOrigin --> ShapeIR : source and path
ProfileOrigin ..> ProfileSourceProvider
Shape ..> ProfileOrigin : authored reference discovery
PlannedCommand --> ProfileOrigin : resolved source identity
PlannedCommand --> BoundaryMapping : producer-specific mapping
ExtrudePlan ..|> BoundaryMapping
RevolvePlan ..|> BoundaryMapping
LoftPlan ..|> BoundaryMapping
TopologyExecutor --> BoundaryMapping : exact observation
TopologyExecutor --> BodyExecution : exact result binding via execution owner
~~~

The last association is a responsibility/dependency through the execution
owner, not a proposal for a second body ledger or proof that
TopologyExecutor currently stores BodyExecution directly.

### 4.1 Neutral source ownership

A profile-producing geometry exposes the original authored source
addresses. Extrude may expose one sketch or one direct planar
expression, Revolve one sketch, Loft two ordered sketches, SheetBase
its blank. A future sweep has a section and guide with different
roles. Do not turn a guide vertex into a section vertex merely because
both are sketch geometry. The provider does not know SolidCraft curve
IDs, inspected faces or CAD operation support.

Retain exact source/index/name through normalization and resolution.
For legacy string selectors, expand and validate names against the
authoritative source, and retain an unambiguous owner-relative address
internally. The current public spelling and serialized contract should
remain compatible wherever possible. In memory, use exact object
identity, not value equality. For serialization, use an owner-relative
address if new internal data must be serialized; never write id(object)
or an observed engine index as authored identity.

Loft illustrates a real unresolved public question: if both sections
have a vertex named "a", a bare name does not identify a unique source
unless the requested role is explicitly defined as a corresponding
vertex pair. Do not invent that interpretation or a new public section
selector in S185 without review. The common internal contract must
represent ordered multiple sources without collapsing them.

### 4.2 One authoritative history decision

Use existing LineageProvider, lineage_of, Relation, Continuity,
MaterialUse and is_applied_repeat. One source-resolution owner returns
the original producer and exact ordered authored receiver path.
Frontend discovery and adapter selection use the same path rules.
A same-receiver operation is a candidate for survival, not a guarantee
that any edge still exists. Do not equate neutral material continuity
with CAD topological persistence.

Definition-level discovery and exact evaluated binding are distinct:
copy/mirror may expose the original definition's names while creating
a new physical result. A boundary must not be crossed using an
earlier observed edge as if it were the same material identity.
Preserve existing frontend discovery on copies where already supported;
explicitly re-observe against the correct result if a future binding
is qualified. Unsupported binding must fail clearly, not borrow an edge
from another body. Join/intersection and partitions require distinct
result/boundary semantics, not an arbitrary traversal of the left tool.

Move and Rotate retain the exact receiver. The neutral path records
ordered transformations once; the adapter applies the existing
qualified matrices. Symbolic transform and scale capability remains
an adapter decision, not a restriction repeated by every producer.

### 4.3 Planner and execution ownership

Translate the already resolved source/path to the exact result key and
producer command in the existing PlanContext. Do not realize an old
producer again merely to discover an edge, because its material may
have been consumed. _CopyPlan.results is currently a copy-dependency
cache, not a universal mapping; do not extend it by an unsafe global
id(ShapeIR) to command-index assumption. Repeated realizations and
multi-command applied spans require context/realization-specific
association. Reuse the current result/feature-span owner, and
validate the planned target ancestry against the resolved path.
Backend command checks remain necessary for exact binding, but must
not independently decide which authored geometry source is eligible.

Use one demanded observation path in SolidExecutor and
TopologyExecutor. A producer's existing plan supplies the mapping
from named source geometry to a physical boundary. An extrusion maps
a vertex along two bounds; a full revolve maps a vertex to a complete
circle about the axis; a loft can map a section edge or a connection
between sections only with proven correspondence. These are legitimate
geometric differences, not separate ownership and selection systems.
Keep shape-specific parameters in the corresponding typed mapping
rather than adding optional fields to every generic pick.

Record observed edge identity and exact adjacent faces on the correct
material result. Rebind the existing identity after subsequent
operations and transforms. Missing, ambiguous, destroyed, split or
foreign geometry fails closed unless an explicit set-selection contract
covers the result. Saved-model edits must retain the intended feature
dependency. Do not substitute nearest-point heuristics or silently
change cardinality to get a passing model.

### 4.4 Consumers must remain producer-independent

Fillet and Chamfer already share EdgeModifierIR and the corresponding
command. They should request the same semantic selection regardless of
producer. Draft consumes selected faces rather than edges; it can
reuse source ownership but must retain its own planar-face and pull
requirements. Sheet flange/hem consume qualified sheet edges with
physical skin/side requirements. The consumer may require a particular
geometry kind; it should not maintain a list of producer classes.

No universal B-rep model in Python, new kernel, global topology
registry, mandatory inheritance base for all operations or reopened
public sketch solver is proposed.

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

The cross-family source and ownership design is the immediate
acceptance condition. This does not authorize implementation of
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
