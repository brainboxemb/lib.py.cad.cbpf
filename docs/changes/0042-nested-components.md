# Change 0042 — S19 Nested component contexts

Status: approved by maintainer, 2026-12-01; naming extension approved in the subsequent API discussion. Issue #100.
Prerequisite: S18 permanent dev qualification 46645493211 passed.
S19 is nesting, not the previously proposed locking step. Locking remains
deferred without a step number. S20 is Shape mirroring.

## Proposed public contract

No new Assembly class, group manager or separate instance() method is required. Extend
the existing Component context to allow child component contexts.

~~~python
from forge import Box, Component

with Component("Frame") as frame:
    Box(80, 40, 4)

    with Component("Bracket") as bracket:
        Box(20, 10, 6)

    bracket.at(x=-25, z=5)
    right = bracket.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
~~~

Two definitions, Frame and Bracket. Frame owns one local body and two
linked Bracket placements. At design root there are two linked Frame
placements. Each Frame instance has the same two local child placements;
the native model therefore displays four world paths to Bracket and
six world bodies in total. No geometry duplication when copying Frame.

- A component may own solid roots, child components, or both. A
  nonempty assembly-only parent is valid. Truly empty components remain
  rejected. Nested decorated components use the same context.
- Child `copy()`, `move()`, `rotate()` and `at()` work while their
  owning parent is being authored. Coordinates and rotation axes are
  relative to that parent, not the design root. Copy inherits local pose
  at copy time. Parent movement changes world placement, not local
  child positions. The child definition and placement structure are
  shared by all copies of the parent.
- After leaving a parent context its internal definition is frozen.
  Do not permit root-scope moves of escaped child handles or copying
  across sibling parents. Reparenting, copying an external definition
  into another owner, editing a particular world path inside a shared
  assembly, and joints/grounding/constraints are separate contracts.
- Explicit `model = frame` selects the completed Frame with all its
  internal children and actions, plus its own root-scope placement
  actions; omits its root-level copies. Selecting a child from outside
  its owner is rejected rather than silently promoting it to root.
- A decorated parent may return None and author nested components.
  Existing single-Shape return validation stays unchanged: returning
  a solid while also authoring children is ambiguous and rejected.
  No implicit unions or cross-owner Boolean operations.

## Naming and child access (approved direction)

~~~python
@component(name="Mounting Bracket")
class Bracket:
    def __init__(self, width=60):
        self.width = width

    def build(self):
        Box(self.width, 40, 10)

with Component("Frame") as frame:
    left = Bracket(name="Left", width=80)
    right = left.copy(name="Right")
    right.move(x=100)

second = frame.copy(name="Second")
left_ref = frame.child("Left")
right_ref = second.child("Right")
~~~

Support both @component and @component(name="..."). The decorator name
is the definition name; absent it uses the Python class name. Invocation
name is an optional first occurrence label, consumed by the factory and
not forwarded to the model constructor. The keyword name is reserved;
reject constructors that explicitly declare it, with a clear diagnostic
rather than silently binding the wrong parameter. Do not add instance().
Component("Bracket", occurrence_name="Left") gives a context-based
first occurrence label without breaking the existing Component(name=...)
definition-name keyword. Component.copy(*, name=None) and
Occurrence.copy(*, name=None) set a new occurrence label, never inherit
the source label. Names are trimmed nonempty strings. Explicit labels
are unique among siblings (including root siblings); unnamed occurrences
remain supported. Keep definition name and occurrence label separate.
The label is Forge-owned; not a native occurrence rename. Native
SolidCraft 0.50/0.52 occurrence.copy and MitCAD 0.77 copy_occurrence
have no label parameter. component.rename renames the shared definition,
not a placement. Production ModelInstance.copy(name=...) similarly
uses semantic occurrence labels for replay references, not native renames.
No AST/variable-name inspection.

Proposed narrow lookup: Component.child(name) and Occurrence.child(name)
select a direct child by explicit occurrence label or, when unambiguous,
by the definition name of an unnamed child. If no match or multiple
matches, report a diagnostic; do not guess native generated suffixes.
Return a read-only semantic child path reference, supporting chained
child(name) for deeper descendants. Distinct parent copies have distinct
paths to the same shared child definition. Lookup neither edits nor
creates an occurrence, and exposes no native IDs. Keep mutation scoped
to ordinary handles in the active owning parent context; no path-specific
mutation, geometry queries or attachment support yet.

## Neutral IR and frontend ownership

Extend ComponentIR.objects from a solid-only tuple to an ordered local
owner sequence of ShapeIR, ComponentIR, OccurrenceIR and PlacementIR.
The root ModelIR continues to permit its existing planar roots; a
component does not accept standalone planar roots. Reuse S18 ordered
copy/placement intent and model-local identity checks at every owner
boundary. Serialize each nested owner using its own zero-based local
indices for source and target; no path of native IDs, names or predicted
IDs in neutral IR. Store optional occurrence labels on initial ComponentIR and OccurrenceIR;
omit absent labels in serialization to preserve S18 fixtures.
Validate nonempty owners, earlier sibling references,
and unique definition/placement identities recursively before editing
the native design. Separate independent equal-named definitions remain
distinct. Reject reused definition objects in distinct owner trees
rather than inventing implicit cross-owner sharing. Authoring scopes
are stack-like; failed nested contexts restore the immediate parent
and never register their failed definition. Prevent escaped children
from being explicitly selected as root. No generic graph/assembly
manager is necessary.

## Native execution

SolidCraft 0.50.0 component.create accepts explicit parent component
ID and optional parent_path; component.activate accepts component and
optional occurrence/path. Use observed native parent identity, activate
the appropriate owner before creating geometry, and restore the
immediate parent after each child completes. Restore design root at
successful execution end. Reuse existing solid plan translation and
typed commands; validate complete recursive plans before native edits.
Keep the existing flat S18 requests unchanged wherever possible.

Execute each definition's ordered local roots/actions once, before
any later copies of that definition. Native occurrence.copy defaults
to the source parent and shares the entire definition, including nested
contents. Validate returned identities and parent scope; never traverse
copies to rebuild children. Native occurrence.move defaults to local
space; use its absolute rigid matrix semantics in the parent frame.
Store pose and observed IDs for each authored placement, not one
mutable world pose per definition. Native world-path selection is not
needed in this scoped authoring contract; if a required native operation
cannot be disambiguated, fail explicitly rather than guess a placement.

Retain flat result compatibility and add parent ownership evidence
only where needed. Native component.list and geometry measurements
are independent verification. Distinguish created definition bodies,
authored occurrence IDs, and expanded world instances; a repeated
parent naturally expands child world paths without new child IDs.

MitCAD 0.77.0 create_component inserts into the active component;
hybrid/part/assembly policy can prevent insertion (placed_in,
instead_of, placement_warning). A future adapter must reject or
explicitly handle that behavior, not silently accept a sibling.
activate_component, copy_occurrence and set_occurrence_transform have
native counterparts; exact hierarchy/transform semantics are not yet
qualified there. No second backend or runtime upgrade in S19.

Production Forge comparison: pinned revision
538faa7e999b5b40c111d1a7c105bbceb15c7ce5, frontend/model_assembly.py
Assembly.group(name) creates native nested hierarchy without changing
mechanical attachment relations. Preserve the reusable-definition and
native-hierarchy meaning. Lexical nested Component contexts and
parent-local operations are the experimental API; do not claim parity
with production grouping, attachment, configuration or Assembly APIs.

## Acceptance

- Naming: bare and named decorators, constructor kwargs forwarding,
  initial and copy labels, duplicate sibling labels, same label in
  separate owners, reserved constructor keyword diagnostics; named and
  ambiguous child lookup, distinct paths for linked parent copies.
  Native command requests do not pass semantic occurrence labels.
- Backend-free: exact nested IR fixture including local references
  and action order; assembly-only and mixed parents, three levels,
  nested decorator, and explicit parent selection.
- Unit errors: empty owner, standalone profile, cross-owner geometry,
  escaping child placement/copy/explicit selection, forward/foreign
  local reference, reused owner identity, and exception restoration.
  Update only S19 copies of earlier tests whose intentional nesting
  restriction is superseded; retain other S18 contracts.
- Scripted connector: explicit observed parent IDs and activation
  restore, one build per definition, local child copies/moves, parent
  copy without rebuilding children; reject wrong native parent or
  activation response. Retain independently authored expected requests.
- Native: actual parent/child hierarchy and body ownership, two
  linked root Frame placements, two authored child placements shared
  by both Frame instances. Verify six measured world bodies, volumes
  and transformed bounds including rotated parent and nonzero child
  local offsets. Confirm local child pose is unchanged by parent
  movement, root activation, and save/reopen hierarchy and geometry.
  Additional assembly-only and nested decorator proof as needed.
- Publish exact Python source, neutral IR, actual native file, preview,
  verification, component tree, and session logs. All active-step
  gates green. S1–S18 frozen. No joints, mirror, lock or solver.
