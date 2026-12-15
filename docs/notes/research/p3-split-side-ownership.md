# P3e follow-up — Oriented partition result ownership

2026-12-14. Research/design only; do not activate a dependent numbered
step until S165's permanent evidence and immutable archive are verified.
S165 Ready run 49340599061 accepted a terminal complete partition and
merged as fe3ee09f0051c91aac3b95f0dd2fa18bf2dbd5c8. Refs #1044,
#1030, #1032, #1036 and Change 0434.

## Approved target and distinctions

```python
parts = stock.split(Plane.YZ.move(x=section_mm), keep=Keep.BOTH)
left = parts.negative
right = parts.positive
```

A side is the intersection of the authored material with the respective
oriented half-space, potentially containing multiple disconnected solids.
It is not the first or second result in a list. A side reference is not
a request to delete the other side. Retention and downstream operand
selection are different demands.

Candidate authoring rules for the follow-up:

- The partition has one exact producer and two disjoint result roles.
  Reading a side reference is non-destructive; repeated reads identify
  the same authored result, not a copied body or another split feature.
- Consuming a side with a downstream operation transfers ownership of
  that side only. Its sibling remains live. Reusing an already consumed
  side as a separate material root must follow the existing exact
  ownership rules; do not duplicate it implicitly.
- Keeping both sides and selecting the complete partition for export
  must preserve the S165 behavior. A model containing downstream side
  operations must account for both sides' final material inventory.
- `Keep.POSITIVE` or `Keep.NEGATIVE` explicitly excludes the opposite
  side from final material, not merely from the Python return value.
  Explicit model selection of an individual side requires a reviewed
  retention rule consistent with the existing compiler selection
  semantics; a mere property read must never delete material.
- A scalar downstream operation may bind only a proven stable scalar
  side. A complete-set operation must resolve all current members,
  including members added after saving. No implicit member selection.

## Existing execution owner

The current BodyExecution ledger records a single live owner index for
each observed body. S165 can store all pieces under one index.
Aliasing the same handles under several ordinary result indices is not
compatible with that invariant. A partial transfer from the aggregate
also makes its existing final-root check fail.

The next design must extend the existing ledger's result representation
to support disjoint roles of one producer and an atomic side transfer,
not add another material registry or create a synthetic split for each
side. Planner validation must distinguish producer identity, selected
role, demand (scalar/complete set) and final roots independently of
observed body count. A side reference carries no SolidCraft name or
feature handle in neutral IR. The adapter owns the physical binding.
A repeated side read or a failed transfer cannot mutate the ledger.

## Adapter capability boundary

The pinned SolidCraft 0.61.0 evaluator stores the original body name on
the first positive piece, the first negative piece next, then additional
disconnected lumps. Its SplitBodyParams has no side retention option.
Its RemoveParams is a fixed list of body names. The newer default
branch's keep_name_at is a point-based single-member naming preference,
not a dynamic oriented half-space selector, and is absent from the pin.

Thus a bounded convex two-piece source may support one managed split
and one managed removal of the opposite observed piece. This still needs
saved replay proof: #1036 adds both plane-normal signs and both retained
sides, preserving an independent witness and exact feature identities.
The initial observed count alone cannot establish convexity or stable
scalar sides across valid edits. Do not silently use fixed-name removal
for arbitrary concave stock, since new members can appear on the
discarded side. The complete-set gap #1032 is distinct from #1030
individual logical member identity.

For full dynamic side semantics the engine must resolve the split
producer and oriented result role at each replay, either for retention
or as an operand group. This is a required capability, not a claim that
the current schema supports it. No Python repair, geometry sorting or
name-suffix workaround. Keep the bounded scalar feature and general
side-set contract distinct.

## Acceptance matrix

| Case | Independent observable |
| --- | --- |
| Both sides, no continuation | One split feature, both complete sets, original S165 output |
| Repeated side read | Same producer and role, no extra feature or body |
| One side transformed/cut | Other side and witness unchanged; exact final membership |
| Both sides independently transformed | One partition; two exact subsequent operations, no repeated execution |
| Duplicate/stale side consumption | Explicit rejection, unchanged authored roots |
| Explicit positive/negative retention | Correct side under either normal sign, exact volumes and bounds |
| Plane misses then restored | Explicit split error, restore same feature and side roles |
| Concave 2-to-3-to-2 pieces | Each side's complete current membership, no frozen list |
| Shared definition | Both placed occurrences share edited geometry, poses unchanged |
| Unsupported adapter | Preflight refusal before CAD commands |

Retain fixed-member and fixed-participant counterexamples until the
corresponding general behavior is independently measured. Scale's
stable scalar fixed-pivot implementation does not need to be coupled
to an unproven dynamic side-selector design, but no dependent product
change begins before the S165 permanent/archive boundary.

## Bounded retention checkpoint (2026-12-15, accepted S168)

The existing approved target remains unchanged. This is design preparation,
not approval to begin a dependent product milestone before S169 acceptance.

The measured #1050 run 49347677027 passed ten research cases. The four
convex cases establish both retained sides with either plane-normal sign,
through position and height edits. The four concave cases establish a
counterexample, not general retention: at section x=8 mm and height=6 mm
the intended negative half-space has 504 mm³ but fixed removal leaves
792 mm³, including an unwanted 288 mm³ arm. The complementary direction
works only while the discarded half-space remains scalar. Preserve these
assertions and distinguish them from the two unrelated CNC cases.

Reconfirmed against pinned SolidCraft 0.61.0 revision
4779e45a4dc7e81bded1b43a708281fc55cd3988: eval.rs 34134–34204 forms
positive then negative half-spaces, refuses a non-cutting plane, and
appends further disconnected pieces after the first piece of each side.
eval.rs 30274–30314 preserves the original body name on the first piece.
features_more.rs 961–972 accepts only a fixed body list for solid.remove.
The existing complete partition remains valid for concave stock; its
result order does not establish a general side-membership selector.

Research #1074 adds the independent missing convex cases: retain either
side while an editable construction-plane angle crosses 90, 180 and 270
degrees, edit offset/height, recover a non-cutting plane and reopen.
The initial owner and feature identities remain part of the oracle.
Root replay passed 2/2 in run 49491545780. Extended replay passed 4/4
in run 49492054196 at a9608661eb804a8492f34942967d8e09e9e33ba5:
both root cases and both shared-definition cases. The latter retain
one exact side before occurrence placement and verify two distinct
poses, duplicate authored labels, height/offset/pose edits, normal
reversal, invalid-plane recovery and saved reopening.

### Proposed first implementation boundary

Separate terminal retention from downstream side references. A bounded
implementation of the approved keep argument can initially accept an
exclusive Box with the existing supported relative Move history only.
This deliberately excludes other convex primitives and histories until
measured under the same retention contract. Both sides remain the
unchanged default behavior, including the existing concave cases.
The one-side result stays terminal until a distinct downstream contract
is verified. Reject unsupported histories before executing geometry.
Do not infer eligibility from an observed initial two-piece result.

For the bounded two-piece case, one authored split with retention
may realize two managed SolidCraft features. The adapter must account
for both features and validate the intermediate split and final removal
against the exact owner inventory. The original source is positive,
the unique newly created result is negative; use only the actual
validated identities, not generated name suffixes. The fixed discard
member is valid only within the proven convex scope and while the
split intersects the solid. Saved invalid plane edits must report the
failure, and restoration must retain the intended side and features.

Reuse the current BodyExecution ledger: one terminal retained result
consumes the original source. Avoid registering both intermediate pieces
and a final result as overlapping live owners. A possible bounded
lowering is a compound adapter step which validates both operations and
commits only the final transition, retaining both physical feature IDs
in execution evidence. Review failure handling for a partially executed
backend session; do not claim CAD transaction rollback unless proved.
Alternatively an explicit plan consuming the complete intermediate
result may transfer its surviving member atomically. Do not select one
member through the generic scalar operand function. The implementation
choice needs review against existing SolidExecutor and result validation;
general producer/role selection remains a separate architecture change.

Both root angle replay and definition-local retention evidence are now
available. The implementation must reproduce these independent oracles
through the public API and adapter, including both feature identities
and exact owner inventory. Additional negative coverage must reject
concave/unsupported sources before CAD commands and malformed split or
removal responses before committing the retained ledger result. No arbitrary curved, concave or dynamically
changing discard membership support is inferred. No product source
or runtime has changed in this research branch.

### Terminal lowering design (reviewed against integrated S169)

For the first bounded retention step, keep the same SplitIR and
PARTITION/BOUNDARY lineage. Add the approved Keep enum and optional
keyword-only keep argument; omit the default BOTH from existing
serialized models. No side object, new ledger role or result index is
needed for a terminal retained result. Keep the existing terminal_split
classification even when the retained material happens to be one body.
The current frontend consumption and translator incoming-reference
preflight remain authoritative.

Carry retention intent in SplitCommand as adapter metadata, not an
extra field in the native solid.split_body payload. The translator's
existing stable split predicate must be further restricted for non-BOTH
retention to Box plus supported Move wrappers. Existing complete
partition qualification and supported concave paths stay unchanged.

In SolidExecutor, use the existing split response validation before any
removal, including exact whole-document membership and owner observations.
For non-BOTH, require exactly two identities, with the original target
as the positive and the unique newly created handle as the negative
under the pinned native contract. Select retained/discarded by the
explicit enum, not list sorting or a name convention. Execute one bound
RemoveCommand through ExecutionContext.execute (retaining command
evidence). Validate that its reported removed set is exactly the
discarded handle, no new or changed handles, a distinct valid feature
identity, and the same owner inventory minus that handle.

Commit only a final ValidatedTransition with the retained identity,
the original input consumed, and the managed split feature. Record the
removal feature in the same operation's created_features sequence and
the discarded name in the existing removed_body_names set after both
validations. Preserve chronological split/remove feature ordering.
Do not register an overlapping intermediate owner or select a member
from an already committed terminal partition. Failed intermediate or
removal validation must not call execution.record, expose a partially
validated material result, or continue executing later commands.
A partial native mutation may remain in the failed backend session;
no native rollback capability is assumed.

Test independently: default serialization unchanged; invalid enum;
non-BOTH concave and unsupported sources refused before CAD calls;
malformed two-piece transition, created/changed/removed mismatches,
wrong owner, duplicate feature, failed removal and unchanged ledger;
both sides and orientations; relative Move, parameter height/plane
edits, invalid-plane recovery, exact feature and command evidence;
definition-local retention before two distinct linked occurrence
poses and duplicate authored labels. Use the existing public Split
tests as regression witnesses. This design does not implement or
authorize a new numbered milestone before S169 permanent acceptance.

The added relative-Move witnesses passed 6/6 in run 49493043186,
head 0c0c9e0698e6a08969596e1744f512aaac026a9d. They exercise both
orientations with an editable source translation, while all original
root and shared-definition witnesses remain green. All six explicitly
require an empty changed-body list on removal in addition to the exact
removed identity and empty created-body list. This closes the measured
Box/relative Move scope of the proposed terminal retention candidate.

### Later side references: ownership representation boundary

The current core BodyExecution stores an ordered tuple (or None) per
operation index and a single live owner index per native handle.
operand, operands and final all validate the full result at that index.
Thus a singleton observed at a split side cannot be represented by
duplicating an ordinary index or by treating a partially consumed
partition as fully live. A future result reference could instead pair
the producer index with a semantic role. The same ledger would store
disjoint member tuples per producer role and map each handle to its
one live result reference. Ordinary operations retain the existing
whole-result role and compatibility paths.

Resolve the whole partition only while every role remains live.
Resolve one role only with an explicit role reference and its authored
scalar/complete-set demand; preserve its independent sibling. A
consumer transfers only its selected role, and final accounting
requires the exact union of live roles and resulting roots, without
overlapping whole/side references. Repeated reads must not create
another producer. Dynamic role membership still requires a backend
replay contract; a Python role map at initial creation cannot make a
fixed native name list dynamic. Do not implement this broader ledger
change in the terminal Keep milestone.

Research #1074, run 49493538809 at
41c7c2a2978850dd3f2ddc414918779e931430af, passed eight cases.
The two additional cases bind Move to the original positive result
alone or independently to each oriented convex side. Both exact
physical names retain their role through normal reversal, signed
section edits, independent editable translations, height and reopening.
The unconsumed sibling, witness, owner inventory and distinct feature
identities remain correct. This strengthens the fixed stable role
feasibility, without changing the general dynamic side-set limitation.
The first terminal Keep implementation remains separate from this
later side-reference work.


## S170 accepted / S171 candidate: follow-up role design (2026-12-15)

S170 is permanently qualified and archived. S171 #1079 extends only
the retained single side with relative Move. Focused run 49509322340
passed 2,223 unit, 500 source integration, 17 measured backend cases,
and all selected static, documentation and tooling checks. This is
candidate evidence, not the next accepted milestone. The first measured
candidate exposed that ordinary Move did not preserve the managed
feature ID in its execution result. The corrected scope carries
retained-split metadata on the existing MoveCommand; wire representation
is unchanged. Exact owner membership and the distinct Move feature are
validated before committing the retained material transition.

Independent #1074 run 49507349512 at fa4449e2 passed twelve cases,
including two retained-side Move cases inside a shared component
definition. Subsequent run 49509466315 at 96876360 passed all fourteen
cases. The two additions cut the exact selected positive or negative
convex side with a separate consumed tool, with independent bounds and
volumes for both sides, an unrelated witness, exact feature history,
plane-normal reversal, cutter and stock parameter edits, and reopening.
These are direct command feasibility results, not a public side access
or general Boolean continuation contract.

### Neutral and authoring implications

A side reference must identify the same authored producer and the
oriented role, independent of any physical body handle. The current
owner validation recursively counts paths through material dependencies
and explicitly requires one path through a Split result and its source.
A legal two-role graph necessarily has two references to one producer;
simply relaxing this check to allow two paths would also permit duplicate
consumption of the same role or independent reuse of the stock. Instead
validate the producer exactly once and the two distinct outgoing roles
separately. Continue to forbid the full partition as a simultaneous
material root or consumer when any role is consumed.

The current frontend authoring scope registers one object root per
identity; register removes consumed operands from that ordered scope.
Use the existing scope and its atomic_registration rollback, not a
second independent body registry. Repeated side access should resolve
the same semantic operand, and material consumption must invalidate
only that role. Any transition from the aggregate root into two
disjoint roots needs to be atomic and must account for the unused
sibling. A read alone must not emit CAD operations or discard geometry.

The current compiler's implicit roots include every current Shape;
explicit model selection can choose a single Shape (even when other
roots exist). A role-aware change must explicitly define or reject
incomplete selected partition roots and stale aggregate selection.
Never silently regenerate a discarded ancestor or lose a sibling when
the user selects one moved side as model. The first bounded design can
require complete disjoint role coverage through implicit owner roots;
the original untouched complete-partition path remains unchanged.
This is a proposed semantic restriction pending review, not a change
to the existing compiler.

owner_dict currently serializes Shape trees recursively; occurrences
and placement actions already serialize owner-local indices. A future
split side serialization needs an owner-local producer reference or
another explicit shared DAG representation to distinguish one shared
producer from two identical but independently authored splits. Do not
derive shared identity from equality, geometry or names, and preserve
the existing default Split serialization. Prove deterministic
serialization, file/memory compilation, ownership and atomic refusal
before enabling backend planning.

Research-only #1080 prototypes producer/role keys in the existing
BodyExecution ledger; ordinary operation indices still address whole
results. It addresses ownership mechanics only, not saved dynamic
side membership or a public API. The prototype deliberately excludes
empty roles until their logical lifetime is defined. The next numbered
implementation must not start before S171 permanent acceptance and
archive. Keep the existing concave counterexample and backend gaps.


### Additional measured ownership and identity controls

The producer/role ledger prototype #1080 at 7bc1a4f0 passed static
checks, all seven architecture checks and 2,221 unit tests in
49509969336. Existing ordinary-index tests remain in the suite.
The four new controls exercise one producer with disjoint roles,
independent role transfer and sibling preservation, multi-member
role-set accounting, and rejection of malformed or overlapping role
records without changing existing live results. The owner-local
reference is scoped to its execution ledger, not globally unique.
The planner must reject foreign-owner references before lowering.
Do not merge this research branch as a product change.

The direct-command oriented replay #1074 at 47c5610c passed all
sixteen cases in 49510060445, including initially zero parameterized
Move on each retained side. SolidCraft still reports a distinct
managed Move feature and exactly the retained changed-body identity
when the initial evaluated translation is zero. Subsequent nonzero
edits, invalid partition recovery, independent material bounds and
saved reopening pass. This supports the strict S171 response contract
without weakening changed-body checks for an initially zero expression.

### Bounded public side-access design questions

The approved target names are parts.positive and parts.negative.
A future first implementation should be bounded to Keep.BOTH on the
existing stable Box/Move family, with one Split producer and two
explicit disjoint roles. The direct cut cases are capability evidence,
not a reason to admit all Boolean/modifier consumers in the initial
side-access step. Qualify relative Move and independent sibling
preservation first, then extend only supported compositions.

One possible authoring sequence is to cache two immutable role views
on the complete partition without registering independent geometry
on read. The first consuming operation would atomically replace the
aggregate root with both role roots, then consume the chosen one
using the current authoring scope. A subsequent read of the other
view would resolve the same object; reuse of the consumed view would
be rejected. Do not give the partition a mutable geometry snapshot
or silently create a fresh split from the original stock. Evaluate
this approach against direct IR construction, configuration and
feature capture before implementation. An alternative eager role
registration requires a canonical untouched aggregate representation
to preserve the existing no-selection contract.

For neutral validation, separate the material-use count for each
role from traversal of the shared producer. Visit the actual producer
and its exclusive stock once, require distinct role references in the
same owner, forbid a simultaneous aggregate root, and require complete
material accounting across the final owner roots. Do not broaden the
existing generic duplicate-source permission. The SolidCraft translator
must likewise realize the partition once per owner, carry exact
producer/role operands instead of adding a dummy CAD operation per
selector, and check availability and final roots per role. Existing
copy-dependency scheduling, named-feature history and component
execution must remain separate from this material-role identity.

For inspection serialization, a deterministic first-use producer
reference is preferable to a runtime object ID, a CAD body label or
structural-equality deduplication. Review an optional owner-local
partition declaration table (or an equivalent explicit shared DAG
encoding) that appears only with authored side references. Existing
non-side models retain their exact serialization. Two independently
authored but geometrically identical producers must remain distinct.
A bounded Move-only serializer may reuse existing recursive Shape
payloads while making their shared producer identity explicit; do not
introduce a broad new generic serialization framework merely to
support this first case. Round-trip/source equivalence and exact
producer count need proof before selecting an encoding.

The compiler's existing implicit root path is a suitable first
boundary to account for both independent final sides. The behavior of
an explicit model variable that selects only one role or a consumed
aggregate is a material contract decision. Recommend explicit refusal
for incomplete/stale role selection until a separately approved way
to request a single side exists; Keep.POSITIVE/NEGATIVE already
provides explicit removal intent. This avoids silently discarding
the sibling. No public side-access contract has yet been implemented.


### S171 Ready and side-scale follow-up evidence

S171 full Ready run 49509659839 passed at 96d5e099 with 2,223 unit,
500 source integration, 539 tooling, seven architecture and 876 measured
SolidCraft cases. The full qualification uses the unchanged existing
composition evidence and API validation gates. Exact tested merge tree
a7236b0761ceabfdb71a5683c68d8f69f660fa60. Permanent DEV qualification
and archive remain separate acceptance requirements.

Research #1074 at a77d7247 passed all eighteen measured cases in
49510616416. The two added cases scale only one exact oriented convex
side about a fixed owner-local point. They independently check the
selected geometry, untouched sibling and witness, feature identities,
owner inventory, normal reversal, factor/height/offset edits, invalid
factor and recovery, and saved reopening. This expands the direct
command feasibility evidence but does not expand the S171 public
contract. No general dynamic membership, associative pivot after
partition, or arbitrary post-partition operation is established.


### Concrete planner integration boundary after S171

Review of merged S171 source 39aca410 confirms that the adapter already
has distinct material-demand and feature-index paths. PlannedCommand's
target/tool and final root references are currently integers, while
operation_sources, projection_sources, named feature spans, configuration
bindings and complete-set Pattern feature sources address operations.
A later role-aware planner must not replace every integer index with a
material key: only an actual material operand or final root requires the
producer/role reference. Keep feature indices as command indices and
keep the fixed-participant and projection paths outside the first
Move-only role implementation.

SolidExecutor creates a separate BodyExecution for each local solid plan,
binds scalar operands through operand(), and commits only after command
response, owner and topology checks. Reuse that execution scope. On a
role-demanded stable convex Split, record its two validated disjoint
outputs once instead of recording a terminal aggregate and duplicating
or moving a selected handle into a fake operation. For ordinary BOTH
with no side consumers, retain its existing unrestricted terminal
partition path, including changing concave cardinality. The exact
two-result restriction belongs only to the qualified role-aware plan.

The S171 retained Move metadata already requests pre/post owner
observations, exact target transition validation and a managed feature
identity. A role-bound relative Move needs the same behavioral guarantees,
including initially-zero parameter expressions, rather than a second
Move command or different wire payload. Review a common, strictly
scoped managed-Move validation contract before changing that metadata.
For this first role scope, reject role-bound topology references and all
other consumers before any CAD commands. Do not infer named-feature
binding from the list of physical feature IDs: the existing named
feature ledger and the chronological created_features list have
different responsibilities.

Acceptance must cover two independently authored but geometrically
identical partitions in one owner, one split command per producer,
independent side operations in either order, exact preservation of
unconsumed siblings, no duplicate ancestor execution, stale or
overlapping roots, cross-owner rejection, and untouched ordinary
BOTH behavior. Use the existing exact-head and permanent qualification
gates. No product implementation is begun while S171 acceptance is
pending.


### S172 bounded implementation and refreshed feasibility evidence

S171 permanent run 49511250802 and Extended 49512419290 passed;
snapshot/step0171 is archived. DEV roadmap #1083 preserves the existing
P3 order and defers stacked bridges to P5 (#1082).

The ledger research branch #1080 was synchronized with accepted DEV
and passed 2,231 unit tests and seven architecture tests in run
49521508042 at 2959352f. The added controls distinguish equal role
labels belonging to different producers, prevent historical physical
handle reuse from resurrecting a consumed result, and transfer an
entire producer aggregate without overlapping material ownership.
The direct command research branch #1074, at 57ce4c0d, passed twenty
measured cases in run 49522274765. The two added shared-definition
cases move both sides independently in either order before placing
linked occurrences. They measure exact world-space results and
definition-local membership through normal reversal, editable
geometry and translation, invalid-plane recovery and saved reopening.

Change 0441 (#1084) begins the bounded S172 product candidate:
explicit neutral SplitSideIR, deterministic owner-local producer
indices, lazy frontend views with atomic first consumption, explicit
incomplete-selection refusal, and one role-demanded Split execution
through the existing owner ledger. A role-bound Move uses the existing
managed Move response checks. Static, unit and source integration
qualification passed in 49523418735 at a3877450, before the measured
product replay and executable public example were added. This is
candidate evidence only; full exact-head qualification, permanent
DEV and archive are still required.

For later P3e consumers, keep the direct-command cut/scale feasibility
separate from public acceptance. A side consumer may transfer exactly
its selected role while leaving the sibling live; a consumed tool must
remain exclusive to its owner. A cut can change output cardinality, so
the first downstream cut contract requires independent stable-scalar
evidence and explicit refusal of changing membership. General dynamic
side membership is not solved by the producer/role ledger alone.


### S172 measured product scope and next scale feasibility

Exact candidate head 4fe49ff09e39d0eac0ed9df5c40e13d6a57c9965
passed focused qualification 49524521476: 2,243 unit, 504 source
integration, seven architecture and thirteen measured CAD cases.
The new cases cover independent moves on either or both sides,
root and shared definitions, parameterized initially-zero translation,
repeated moves, normal reversal, invalid-plane recovery, source and
plane edits and saved reopening. Two geometrically equal independent
producers remain distinct through actual native execution and height
edits. The public example measures two closed 480 mm³ bodies, one Split
and two Move commands, with no removal. Both roots must be within one
contiguous owner-local solid group. Full Ready 49524872532 was started
at this exact head; focused acceptance alone is not DEV acceptance.

Research-only #1074 at 0051be9e passed twenty-two measured cases
in 49525214364. Two added cases independently apply fixed-origin
anisotropic Scale followed by relative Move to both oriented sides in
either order inside a shared component definition. One scale initially
evaluates to one. The independent oracles check affine bounds and
volumes, role and feature identity, the unrelated root, owner inventory,
linked occurrence placements, editable scale factors, section and height,
normal reversal, and saved reopening. This is native feasibility,
not a public Scale continuation contract.

The next fixed-point side-transform candidate can reuse ScaleCommand,
its exact receiver/owner response contract and the role-aware operand
path. Do not derive a fabricated origin or datum from a Split side.
A fixed owner-local point is independent of the side's geometric
center; associated center/vertex, rotations requiring an authored
origin and arbitrary downstream consumers remain separate. The neutral
side-history traversal and owner-local serialization must preserve the
exact shared producer through any newly supported transform. Extend the
bounded operation family in planner and validation together, not merely
relax the frontend terminal guard. Do not allocate a numbered step
before S172 permanent acceptance and exact archive.
