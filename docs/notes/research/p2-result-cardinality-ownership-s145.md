# P2 — Result cardinality and ownership: concrete design review

Issue #947, design preparation only. Baseline CBPF DEV
`db63667b8b087677d0a3cd012f59c7aefead1942` (accepted S145 plus
documentation closeout); SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No P2 API or numbered implementation step is approved by this note.

## 1. Existing behavior and underlying limitation

The public Shape facade wraps a ShapeIR regardless of result cardinality.
A body pattern and independent Text2D extrusion can each create several
bodies, yet return the same Python type as a one-body Box. The public
operations are therefore syntactically present even when their result
cannot participate in the next operation. The restriction is currently
enforced at translation time.

The [ShapeTranslator.plan_model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/backend/solidcraft/translators/shape.py#L130-L265)
returns one final command index per authored root, and prohibits using a
whole-body pattern or independent lettering as a dependency. The
[PlannedCommand.bind](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/backend/solidcraft/translators/plan.py#L39-L85)
contract binds a scalar target and scalar tool from a list of observed
body names. The response boundary already has a tuple of identities,
and validates pattern cardinality, but does not support a general
multiple-target applied operation. Independent lettering is a special
multiple-new-body exception; an applied extrusion must preserve its
exact receiver. Extending only Shape's methods or subclass hierarchy
would leave the execution restriction in place.

Component and Occurrence represent linked definition versus physical
placement; their copy methods intentionally create a linked occurrence.
A body copy shares source history but can receive subsequent independent
operations on a distinct body. It is not a linked occurrence or an
independent component history clone.

## 2. Result type × downstream capability

The following is a review of supported subsets, not a claim that every
instance of a type permits every method. V = verified subset;
P = partial; R = explicit restriction; U = unverified design review;
N = different semantic operation, not a meaningful direct call.

| Result | Transform / copy | Boolean or applied feature | Pattern / mirror | Presentation | Owner and references |
| --- | --- | --- | --- | --- | --- |
| Ordinary single solid | V | V, supported tool/receiver families | V, body or applied feature scope | V, final body | V, exact same-owner datum |
| Applied cut/join/modifier | V as resulting solid | V, bounded continuation | V, exact applied identity/group | V, final body | V, receiver history only |
| Applied pattern or feature mirror | V as resulting solid | V in bounded families | V, selected generated members only | P, review combination | V same receiver, turned-owner variants reviewed separately |
| Independent whole-body pattern result | R downstream dependency | R | R | U, group-wide material semantics not established | R no explicit member selector |
| Independent lettering result | R move/copy | R as operand | R | R explicit name/material/appearance | P multiple bodies in one exact owner |
| Several independently authored bodies | V individually | V individually | V individually | V individually | P explicit authored name; no generic group operand |
| Sheet-metal body | P sheet scope rules | P physical cut/forming | P limited applied repeats | P | P formed/flat constraints |
| Component definition + first placement | V placement / linked copy | N material Boolean | R occurrence pattern API; mirror body is distinct | V definition presentation | V exact local named datum and child path |
| Linked occurrence | V independent pose / linked copy | N material Boolean | R occurrence pattern API | V shared definition; independent variants via factory | V exact occurrence path |
| Independent cloned component history | R no public clone | N | N | U | R no authored clone contract |

A multi-body terminal result is not automatically a component. An
occurrence set is not automatically a set of independent editable body
histories. Keep these distinctions in the public and neutral contracts.

## 3. Upstream and current test mapping

| Scenario | Upstream verified behavior | Existing CBPF evidence and gap |
| --- | --- | --- |
| C11 occurrence pattern | [component_pattern_follows_its_count_parameter](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1236-L1287): components argument, count 2→4→2→4, existing copy ID retained, positions 0/30/60/90, reopen and count 3. | TEST-OCCURRENCE-INSTANCE-NATIVE and TEST-OCCURRENCE-INSTANCE-EDITABLE prove linked geometry and independent placement, not an occurrence pattern or changing membership. |
| C18 participant set and consumed bodies | [separated_profile_cut_preserves_participants_and_removes_only_consumed_bodies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L436-L470): A consumed, B=210, C=250 explicit / 210 automatic; reopen and undo/redo. | TEST-EXTRUDE-DETACHED-NATIVE proves two regions on a single 40×30 plate; exact target list, volume 1200*h−48*d and saved edits. Does not prove multiple participants or consumption. |
| C25 cross-owner body copy | [a_body_copy_keeps_its_placed_position_in_another_component](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs#L43-L83): six owner/rotation cases, independent copy history owner, original unchanged, world bounds and volume 6000, reopen. | test_body_copy_native.py proves independent same-owner copy and subsequent separate cut; test_body_copy.py::test_cross_group_copy_is_not_rebuilt rejects before commands, and ::test_copy_within_component_is_one_native_source proves exact same-owner plan. |
| C26 independent component clone | [generated_feature_parameter_dependencies_are_independent](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L254-L278): source/clone parameter identities differ; volumes 16→36 and 16→64 independently. | Component.copy and Occurrence.copy intentionally remain linked; factory instance and variant tests are not independent history clone tests. |
| Terminal solid pattern | Upstream body pattern and count tests support observed copy inventory and edits (C10). | SPEC-SOLPAT-BODY explicitly terminal. TEST-SOLPAT-TERMINAL-BODY asserts move of result fails. Preserve this negative test until a reviewed contract changes it. |
| Terminal lettering | S140 introduced multi-region extrusion as separate solid bodies, not a new general result group. | TEST-EXTRUDE-TEXT, TEST-EXTRUDE-TEXT-OWNERS prove independent volumes and disjoint owner inventories; test_text2d.py::test_standalone_text_rejects_single_body_operations covers move, cut, name, material refusal. |

## 4. Proposed neutral contract review

Do not start by inventing a BodyGroup class or replacing ShapeIR.
First define observable result semantics and the smallest necessary
representation, preserving all existing serialized forms.

| ID | Proposed obligation |
| --- | --- |
| IR-P2-01 | A result has an authored operation identity, owning definition, semantic result kind (one body, body set, occurrence set) and explicit membership contract. Feature membership from P1 is independent of body membership. |
| IR-P2-02 | Distinguish exact single-member selection from whole-set operations. A single-body consumer rejects ambiguous/missing members; never pick the first observed body by position in a response. |
| IR-P2-03 | Body-set membership may be fixed, parameter-driven, or dependent on topology. State which cases are supported before exposing a stable member reference. Runtime names are observations, not neutral identifiers. |
| IR-P2-04 | Placement is not body identity. A linked occurrence references a shared definition and its own pose/path. Copying physical body geometry into another owner is a different operation with explicit source and destination frames. |
| IR-P2-05 | A multi-participant applied operation declares exact targets, consumption/split policy and expected resulting owner set. It may preserve, remove or create members only as its contract permits. No implicit scene-wide cut. |
| IR-P2-06 | The existing command plan/ledger must validate all observed result identities, owners, cardinalities and allowed transitions before committing them. Reuse the tuple of validated identities already present. No second registry and no fabricated names. |
| IR-P2-07 | Saved edits distinguish surviving member identity, removed members and newly created members. Reopen must not silently retarget a reference after a count/topology change. Define refusal before authored mutation wherever decidable. |

No new wire keys or Python syntax are selected here. The first proposed
checkpoint is internal analysis of result and target semantics, with
source-only tests. A user-facing extension requires an agreed change
document and bounded acceptance. Existing single-body paths and
serialized IR must remain compatible.

## 5. Initial test-first scenario inventory

Use existing pytest layers and controlled backend fixtures. These are
independent expected results, not executed new tests.

| Case | Example operation chain | Expected result / disposition |
| --- | --- | --- |
| 01 | Box → move → cut | Same body; one target; exact receiver preserved (existing). |
| 02 | Box → copy → independent cuts | Two bodies, different downstream histories, one original realization (existing). |
| 03 | Box → body pattern 3 | Three separate bodies, seed included, exact stations (existing). |
| 04 | Body pattern → move | Current explicit refusal; candidate whole-set transform only after reviewed contract. |
| 05 | Body pattern → select member → fillet | Proposed exact member identity; siblings unchanged; reject unavailable member. |
| 06 | Body pattern count 3→5→3 | Surviving identities and exact positions; no stale reference substitution. |
| 07 | Body pattern → copy/mirror | Distinguish entire set from one member, no implicit fusion. |
| 08 | Text "IO" → extrude | Two closed bodies; I/O areas and counter preserved (existing). |
| 09 | Text extrusion → move | Current refusal; assess whole-set translation without decomposing glyph history. |
| 10 | Text extrusion → material | Current refusal; decide definition-wide/group/member presentation separately. |
| 11 | Text edit "IO"→"III" | Explicit membership policy for removed/new glyphs; no index-based accidental retargeting. |
| 12 | Two disjoint sketch regions → one plate cut | One exact receiver, two cavities, saved parameter edits (existing). |
| 13 | Three targets, explicit cut participants A/B | A removed, B=210 mm³, C=250 mm³, exact body inventory. |
| 14 | Same cut with all three explicitly selected | A removed, B/C=210 mm³, no extra bodies. |
| 15 | Cut splits one body | Exact produced member set and names/ownership; new behavior requires review. |
| 16 | Foreign target or ambiguous member | Refuse before execution where resolvable; no changed roots or unrelated bodies. |
| 17 | Component copy + shared height edit | Two occurrences, one definition, independent poses, same geometry (existing). |
| 18 | Occurrence pattern count 2→4→2→4, reopen to 3 | Preserve surviving occurrence ID and correct owner-local transforms (upstream witness). |
| 19 | Body copy from rotated component into root or rotated owner | World geometry unchanged except requested 5 mm translation; source untouched, exact destination owner. |
| 20 | Independent component history clone, edit original then clone | Distinct parameter identities and independent volumes; never change linked copy semantics. |

These cases intentionally distinguish existing regression obligations
from proposed behaviors. Use independent stub replies to check exact
selected member/owner, request targets, cardinality transition and
refusal. A stub is not evidence that SolidCraft generates the expected
geometry. Actual CAD witnesses should be few and explicitly tied to
each approved new behavior.

## 6. Proposed delivery order

- P2a: result/member and owner/target contract, no public extension.
- P2b: explicitly chosen body-set operations and member selection.
- P2c: multi-target cut, consumption/split contract and saved edits.
- P2d: linked occurrence patterns and independent clone/cross-owner copy
  only where approved. Keep clone distinct from existing copy.

Do not reserve milestone numbers or start P2 implementation before the
current P1 verification checkpoint. Exact consumer acceptance is still
separate. Other engine features and all broad P3–P5 coverage remain open.

## 7. Exact internal reuse and first checkpoint boundary

The owner-local [BodyExecution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/src/cbpf/backend/core/execution.py)
already stores ordered tuples of opaque body handles per operation.
Its record method validates duplicate, live and consumed membership
before mutation; final(roots) requires the planned roots to account
for every surviving body. The deliberately scalar operand(index)
rejects a multiple-body result. This is the right existing owner of
observed membership, not a reason to create a parallel result ledger.

The SolidCraft solid executor uses operand(step.target) and
operand(step.tool), then validate_transition and record. The existing
neutral ShapeIR and PlannedCommand use distinct concepts: authored
geometry/operation identity, plan index, and observed body handle.
They must stay distinct. In particular, P1 operation_refs resolve
receiver-history operations; they must not be overloaded with result
member indices.

The current [ledger unit tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/tests/unit/backend/test_shared_backend_execution.py)
already prove:
- opaque identities and independent owner-local ledgers;
- original plus copy split into two results, final membership exact,
  scalar operand refusal;
- stale/duplicate/missing transitions refused without mutation.

The [response tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/db63667b8b087677d0a3cd012f59c7aefead1942/tests/unit/backend/test_native_result_contracts.py)
already distinguish pattern cardinality by body versus feature source,
validate exact owner fallback, and check independent text body counts.
Do not add these same cases again merely to increase the test count.

A proposed P2a source-only checkpoint could make the requested
operand cardinality explicit at the existing translation/execution
boundary, while preserving all current public outcomes. Its test-first
matrix is:

| Case | Exact input | Required observation |
| --- | --- | --- |
| A1 | No target/tool dependency | No selected body; not an empty authored group. |
| A2 | One result (opaque A), live | Scalar binding A, same command as current. |
| A3 | One result (A), consumed by unrelated operation | Stale scalar refused, no mutation. |
| A4 | Result tuple (A,B), scalar request | Existing exact-one diagnostic unchanged. |
| A5 | Result tuple (A,B), explicitly requested complete set | Proposed ordered tuple (A,B), only if both live. No new public caller in P2a. |
| A6 | Result tuple (A,B), B consumed | Full set refused; never silently return A. |
| A7 | Two equal-volume bodies A/B | Preserve handle identity, never choose by shape equality or response position alone. |
| A8 | Group request crossing owner boundary | Reject unless an explicitly reviewed cross-owner operation is the consumer. |
| A9 | A consumed, B retained, C created | Exact observed set and root inventory; unrelated bodies remain. |
| A10 | Malformed response, duplicate created handle or unknown consumed handle | No ledger mutation; retained feature binding unchanged. |

A5–A9 are proposed semantics, not an already existing public ability.
A genuine new API for selecting a particular member still requires
stable authored membership (e.g. original/copy relationship with
documented count edit behavior); an integer offset into an arbitrary
returned tuple is not such a guarantee. A bare integer index would
be especially unsafe for text whose glyph regions change. Retain the
negative whole-body pattern and independent text tests until a reviewed
step changes their scope.

No architecture restructure is necessary merely to prepare this
contract. Select one supported operation family for P2b after review,
then extend the same owner-local binding and response checks end to
end, with a measured witness. Avoid changing every planner, command or
Shape method at once.


## 8. P3 preparation on S152 — preserve different dependency kinds

Under the revised plan (#959), this is now P3. Historical headings
and case IDs are retained. The source reviewed is S152 accepted
`f59f9e06b117bb0621979529fc21b404261b9b04`; no P3 implementation
or milestone number is approved by this note.

The current `BodyExecution` in
`src/cbpf/backend/core/execution.py` already owns ordered result tuples,
live membership, feature identities and final-root validation. It
rejects stale/ambiguous scalar operands. The current SolidCraft
`SolidExecutor` obtains target and tool using `execution.operand`,
then binds the command and validates its transition in
`src/cbpf/backend/solidcraft/results.py`. The latter currently takes
scalar target/tool and an expected-new-body count, allows multiple new
bodies only for independent extrusion, and imposes separate exact
one-receiver rules on holes, modifiers, sheet history and feature
operations. These are current behavior, not merely inferred from
the public Shape class.

S152 adds a distinct nonconsuming dependency:
`PlannedCommand.projection_sources` binds exact earlier extrusion
steps to their observed sketch/curve identities. It must not be
treated as a body-set target or as material consumption. Preserve
separately the material target/tool, attachment support, applied
feature spans, sketch projection sources, and presentation owner.
Do not place every dependency into an untyped collection merely
because some future operations may accept several bodies.

The current planner explicitly rejects independent lettering as a
nonterminal result or annotated result, and rejects whole-body pattern
results as scalar target/tool dependencies. Do not remove these guards
in a source-only checkpoint. One possible first delivery is to define
the existing single-body versus terminal set result expectation in
the current plan and transition owner, and prove that the declared
expectation agrees with the existing command and observed cardinality.
No public group operation or member selector is required for that
first internal contract. Retain the current public error behavior.

### Narrow implementation review sequence (proposed)

1. Document existing cardinality for direct solid, independent text,
   body pattern, applied feature pattern, copy and remove. Distinguish
   an operation with zero surviving bodies from an absent dependency.
   Verify the exact normal and malformed existing responses at the
   cheapest layer, including a one-copy pattern result that is still
   semantically a body set.
2. Keep the existing ledger and owner scope. If an explicit set
   resolution is needed, require all expected members still live and
   preserve exact identity/order; don't return only surviving members.
   Keep the scalar consumer's exact-one rule unchanged, including
   the existing planner's semantic terminal-result restrictions.
3. Review a single group operation end to end before exposing any new
   public member selection. A stable authored identity must survive
   count edits, not merely pick a current response tuple position.
   Select an exact upstream measured witness and independent oracle.
4. Only then consider multi-target cut with explicit participants
   and consumed/changed/created partition. Reject a response affecting
   a nonparticipant and validate the full owner inventory before
   committing any transition. Do not silently relax the exact single
   receiver rules for holes, modifiers or sheet operations.

The new S153 two-root witness is useful regression coverage for P3
but does not create a body set: two explicitly authored independent
roots retain separate identities and parameters. The S152 earlier
sketch dependency also remains a single exact authored root. Neither
case authorizes grouping, a new class hierarchy or cross-owner
selection. Exact step scope and new public behavior remain subject
to the existing change-first review.

## 9. Pinned production authoring comparison

SCPF source `bd9f4a4749c72be115eec78637ebf75667770cb1`:

- [Shape operators and patterns](https://github.com/brainboxemb/lib.py.cad.scpf/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/frontend/shape.py): join/cut construct BooleanShape with a scalar receiver and a validated CSG operand. Rectangular and circular patterns require an already-applied feature argument. Circular count explicitly includes the original. These are not public selectors over arbitrary body sets.
- [Pattern source validation](https://github.com/brainboxemb/lib.py.cad.scpf/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/frontend/patterns.py#L188-L202): one Shape or a nonempty sequence of Shapes is accepted only when every source is contained in the receiver history. The sequence denotes features, not distinct material participants.
- [Occurrence copying](https://github.com/brainboxemb/lib.py.cad.scpf/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/frontend/model_components.py#L236-L258): copy retains the same reusable definition, inherits placement unless explicitly replaced, clears attachment state, and allocates a new occurrence identity. Assembly addition combines instances; it does not join material.

Consequently production parity does not require interpreting a feature list as a multi-target cut, treating a body set as a component, or changing the existing CBPF linked copy contract to an independent clone. Those capabilities have separate upstream engine evidence and require separate reviewed CBPF semantics. This is a source comparison, not a qualification of new operations.

## 10. Consumer #483 — one patterned tool set, one material receiver

The existing public requirement is `body + post.rectangular_pattern(...)`
(and the corresponding subtraction), not a new feature-pattern API.
The current terminal-pattern restriction must remain until that behavior
is actually reviewed and qualified. This is separate from #975's applied
cut/fillet group, which has one receiver throughout.

At SolidCraft 0.61.0, [CombineParams](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/features.rs#L1006-L1056)
accepts one target body and a nonempty named tool list. The [handler](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L3986-L4069)
resolves those names into stored FeatureKind::Combine tools. Current
CBPF CombineCommand binds one target and one tool, emits a list with one
tool and keep_tools=false. A fixed list of exact observed pattern members
is a plausible bounded next route, but the schema alone does not establish
that a saved count increase adds new tools to the stored Combine feature.
Do not substitute a wildcard or assume dynamic membership.

### Proposed measurable initial witness (not yet executed)

Use a 60×40×5 plate in XY, from z=0 to 5; a detached round post
with r=2, base z=4, height H=8, seed center (10,15). Pattern N=3
along +X at pitch 10. Require three distinct original-inclusive tool
members, then one material receiver with all temporary tools consumed.
Each post overlaps the plate by 1 mm and projects H−1 above it.
The independent volume is 12000 + Nπr²(H−1) mm³; nominal
12000 + 84π mm³. Changing height 8→9 gives 12000 + 96π;
changing count 3→4 at the original height gives 12000 + 112π.
With fixed count, edit pitch 10→12 and require changed centers and
unchanged total volume. All posts remain inside the plate's XY bounds.
A cut companion uses z=3, height 5, so each post removes 2πr²
and nominal volume is 12000−24π. The cut is a blind pocket, not a
through-hole.

Test fixed count and geometry/pitch edits independently of count changes.
For the count-change investigation require all stations, exact surviving
receiver and member/consumption inventory, restoration and reopen. If a
stored tool list cannot track new members, that is a real contract gap:
refuse a parameter-driven count in the proposed operation or qualify a
history-preserving alternative before claiming full #483. A fixed-count
success would not resolve the entire requirement. Do not silently drop
new tools, expand the cut to every scene body, or implement an unrolled
Python loop instead of the associative operation. Retain the separate
terminal pattern and applied-feature pattern contracts.

Only after this detached geometry is proven, review the actual Raspberry
Pi annular post and shell-floor attachment case in #483; attachment adds
exact support provenance and body ownership obligations. This note does
not assign a new milestone or approve an implementation.

## 11. Result expectation review before the first internal checkpoint

Reviewed accepted S153 source `80adec91ac5a3a208325c1bb227b651b0360535b`
(merged; permanent evidence not yet confirmed at this observation).
Current response rules are more specific than a single scalar/set flag:

| Operation | Requested expectation today | Observed result rule today |
| --- | --- | --- |
| Independent primitive, ordinary new extrusion | One | Exactly one created body; no changed/removed body. |
| Independent text extrusion | Number of selected regions | Exactly that many created bodies; no changed/removed body; terminal even if one glyph region. |
| Whole-body pattern | Original-inclusive evaluated count | Retain target among all expected identities; terminal semantic result even when count=1. |
| Applied feature pattern | One receiver | One target retained; feature source count is not body count. |
| Copy / body mirror | One new body | Source retained independently, one new observed identity. |
| Move / rotate / alignment | One existing body | Identity preserved; operation-specific response rules. |
| Rename | One renamed identity | Exact old/new names, no duplicate live/completed name. |
| Remove after mirror | No result for removal step | Exact removed target, qualified dependent mirror may change. |
| Hole, modifier, sheet continuation, direct applied extrude/revolve/loft | One receiver | Operation-specific exact target preservation and feature checks. |
| Generic Combine | Scalar target and scalar consumed tool | Shared response layer can describe retained target plus created bodies, or a removed target; explicit join-required checks narrow some cases. Do not equate this allowance with a qualified split/group feature. |

`BodyExecution.operand` checks observed tuple cardinality and liveness,
not the authored result's semantic kind. The planner already separately
rejects terminal text/body patterns. Therefore merely adding an enum
based on len(result) would lose essential intent. The first proposed
checkpoint should compare planned expectation to the current effect
rules while preserving existing special cases and legacy diagnostics.
Do not narrow generic Boolean transition acceptance accidentally
or broaden eligibility merely because an observed set has one member.

The current response body list is document-wide, while the execution
ledger is owner-local. The current validator accepts unrelated bodies
from other owners when checking the local operation; final(roots)
checks the owner-local surviving inventory. Any future multi-tool
transition must preserve this distinction: verify every participant
before the call and reject unrelated changed/removed bodies, without
claiming that every document body belongs to the current owner.

For A1–A10 above use existing pure response and ledger tests as the
first test owner. Add only missing semantic-kind and complete-set
binding witnesses; do not introduce a second result inventory or
rewrite the command protocol as part of the initial internal step.

### Stable member identity: additional upstream evidence

The pinned engine already distinguishes logical copy slots from a
compacted result list. [feature_and_body_pattern_copy_names_keep_their_slots_when_skipped](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L2306-L2350)
proves both body and feature pattern copy names remain attached to
positions 10/20/30 when the middle station is omitted and restored,
including reopen. [Pinned feature copy names](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L2352-L2379)
explicitly retain empty logical slots in saved history. [Multiple bodies
per feature station](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L8194-L8211)
require distinct station and within-station body indices for name
templates; [removed/split bodies](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L8270-L8295)
are tracked separately from the original identities.

This supports a candidate identity of authored original/operation,
logical station and source member, rather than a compacted ordinal or
inferred runtime body name. It does not by itself prove CBPF's binding
of a selected member after suppression/count edits or dynamic Combine
membership. Require initial and restored exact identity at the same
station, refuse a missing station rather than selecting its neighbor,
and do not use a generated name template as an authored identity.
Reuse existing pattern grid/suppression mapping where applicable; keep
feature spans separate from body member selection. A stable member
selector and its missing-member policy remain a public review decision.


## 12. P3 first checkpoint review after Desktop compatibility

Current DEV `d6600a67f06ce5aa3d048325ffa9e60241391fc2`; software
evidence at `ddf39ffbc533d4d5cf8a1aff35ed95e0ce7fe17b` (Change 0420).
#963 is closed after the real Windows/Linux Bracket and saved-edit
checks. #989 is separate; preserve its current behavior until review.
No P3 milestone number or new public behavior is approved here.

Proposed first checkpoint: **Planned result and operand semantics**.
This is a small internal contract, not a new public BodyGroup or
a second body ledger. Make the current plan's distinctions between
single material result, terminal body set, and no surviving result
explicit at the existing planner boundary. A generic Boolean's
current response permits a varying material result; do not constrain
that behavior in this internal checkpoint. Do not equate an omitted
dependency with a removal result.

Keep count/selected-text-region checks at the current SolidCraft
response boundary; no precomputed count may replace an observed
region count. Keep the existing owner-local BodyExecution tuples
and existing one-body binding. A pattern with count one, and text
with one selected region, remain semantically terminal even if
the observed tuple has length one. Preserve all existing diagnostics,
serialized IR, commands, feature spans, placement, nonconsuming
support and projection references, and owner/presentation behavior.
No new set-consuming caller or public selector is required for this
checkpoint. Add a complete-set binding only in a subsequent reviewed
operation that needs it, rather than adding an unused registry now.

Acceptance review:
- Source-only tests compare the planned result role for a primitive,
  ordinary extrusion, independent text, independent body pattern
  (one and three), applied feature pattern, body copy/mirror,
  removal and generic Combine.
- Scalar dependency on a terminal result still refuses at planning,
  including the one-member case; the existing presentation and
  cross-owner restrictions still apply. The plan does not infer a
  result role from a runtime handle or from a feature-span count.
- Existing pure response and ledger tests retain exact malformed,
  consumed, owner and surviving-root cases. Verify new assertions
  without changing existing acceptance criteria or response domains.
- Public signatures, serialized IR, command sequences, current
  examples and existing SolidCraft geometry remain unchanged.
  Full current-step checks after implementation; no additional
  CAD witness unless a changed execution path actually needs one.

Separate consumer checkpoint #483:
The direct experiment in draft #995, run 49025642770, proves static
Combine tool membership is insufficient for editable count growth.
With three original-inclusive cylinders, join/cut, fixed-count pitch
and height edits, shrink 3 to 2 and restore all passed. Growing 3 to 4
left a separate fourth body, kept the three-station receiver volume,
returned no parameter error and preserved the wrong result on reopen.
The nominal joined receiver volume is 12263.893782901545 mm³; nominal
cut receiver is 11924.601776313848 mm³. Neither changed at count four.

An internal applied-feature repeat is a candidate alternative only
where its material behavior is demonstrably equivalent to the
ordinary shape composition. Test the same plate and original seed
through count growth, shrink, count one, pitch, height and reopen
with the existing applied repeat. Then review the actual shell-floor
annular extrusion and compare saved wall edits. Preserve the authored
ordinary Boolean and terminal pattern as distinct public intents;
do not expose an extra required feature selector. Before using this
lowering, require a single unshared seed and receiver in one owner,
unchanged placement/frame, one exact eligible applied feature, no
independent use of the tool set and no unsupported naming,
presentation, selection or suppression semantics. Do not infer
arbitrary body-set composition from this bounded equivalence.
Check invalid/disjoint stations separately; successful count
growth with all stations inside the plate is not proof of disjoint
join behavior. This is a research/design alternative, not approval
to implement it or to replace an already accepted public contract.

The direct contour draft candidate #990/#991 is also independent of
the result contract: seven focused SolidCraft cases passed including
the two applied linear cut/join repeats, plus 1713 unit cases. It
requires the reviewed API/specification update, complete current-head
checks and integration sequencing before becoming DEV behavior.
The consumer's tapered profile is a normal offset, not a loft
with independent end-section scaling.

### #483 applied alternative and connectivity boundary

The four focused probes in 49026508003 pass. The existing applied
join/cut repeat preserves one closed receiver through count
3→4→2→1→3, pitch and height edits, saved reopen and restoration,
without a separate tool body or Combine. This is a feasible
bounded lowering candidate, not an ordinary pattern-set operator.

The subsequent pitch=30 experiment (49026671057) moves the third
station outside the receiver. Join reports one named Plate with
max x=72 and volume 12276.460153515904 mm³, but the timeline warns
that the joined piece does not touch Plate and Plate has two
separate pieces. The parameter reply contains no errors. Cut has
only two material pockets, volume 11949.734517542565 mm³, with a
warning that one copy removes no material. Both restore correctly.
Thus observed body cardinality cannot substitute for material
connectivity. Review exact SolidCraft warning/connected-solid
semantics and the saved-edit path for a strict ordinary join;
keep cut no-op behavior separate. Do not add a CBPF kernel or
relax existing applied-feature acceptance. Research evidence:
[483-pattern-tool-members.md](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/483-pattern-tool-members-research/docs/notes/research/483-pattern-tool-members.md).


## 13. Proposed S154 review — Planned material result semantics

**Proposed, not assigned or implemented.** Change category: internal
implementation. Previous accepted S153 and Change 0420 remain current.
Public API, serialized IR, protocol requests, observed response acceptance,
existing error codes and consumer source are unchanged. No migration.
This is the first bounded P3 checkpoint, not a public BodyGroup design.

### Exact implementation boundary

The current owner of planned material results is
`translators/plan.py::PlannedCommand`. Its target and tool are exact
prior command indices. The current observed owner is
`backend/core/execution.py::BodyExecution`. Keep that ledger unchanged.

Introduce one derived, nonserialized result role at the existing plan
boundary (no new state or parallel mapping). Its initial uses are the
existing terminal-result checks in `ShapeTranslator.plan_model`.
Distinguish these cases before any runtime measurement:

| Planned command and metadata | Result role |
| --- | --- |
| New independent primitive or ordinary extrusion | Single |
| Independent text extrusion, even with one selected region | Terminal set |
| Whole-body PatternCommand, even when count=1 | Terminal set |
| Applied PatternCommand or FeatureMirrorCommand | Single receiver |
| CopyBodyCommand or MirrorCommand | Single new body, source retained |
| Rename, Move, Rotate, Align | Single body identity (rename changes name) |
| RemoveCommand | No surviving result |
| Hole, edge modifier, plastic, shell, sheet continuation | Single receiver |
| Applied sketch extrusion, revolve or loft | Single receiver |
| Generic Combine | Variable material result |
| Direct primitive cut/join/intersect | Variable material result unless an existing stronger operation-specific check applies |

The last two rows matter: current `results.py::validate_transition`
does not guarantee one surviving body for every applied primitive or
Combine. Keep its exact accepted response domain and legacy diagnostic.
Do not declare these operations single just because their public
Python result is Shape. A variable result may still be bound by the
existing scalar operand check when exactly one observed identity is
live. No new gate on the variable result domain is proposed.

Avoid overdesign: a derived plan property does not need a new runtime
class hierarchy, public enum, ledger, or copied cardinality counter.
No schema or request changes. No change to execution's transition
validation in this first checkpoint. Preserve separate checks for
independent text annotations/root membership, presentation ownership,
copy dependencies, projection sources, and the final surviving roots.
Use the exact original terminal-text and terminal-pattern error strings
in their existing order. Removal is not an absent operand.

### Test and acceptance checkpoints

1. Read the actual current command plan and response tests. Add a
   small source-only table covering each role, including ordinary
   new extrusion versus text, whole-body count one versus applied
   count one, and variable primitive/Combine. Use real planned
   commands rather than artificial string operation names.
2. Refactor only the two existing terminal dependency decisions to
   use the derived role. Preserve independent text's separate
   root/presentation check. Demonstrate unchanged exact refusal for
   count-one and count-three body patterns and single-region text;
   preserve current valid continuation and one-root behavior.
3. Run existing backend response and owner ledger tests unchanged,
   including variable output, consumed identities, foreign owner,
   empty roots and exact-copy/mirror behavior. Check exact command
   plans and neutral serialization via existing tests. No redundant
   runtime queries or new CAD regression solely to prove an enum.
4. Full active-step Ready checks, followed by the normal permanent
   primary and exact immutable snapshot if the numbered checkpoint
   is approved and accepted. Changelog entry belongs in Internal
   implementation; explain explicitly that no previously terminal
   result becomes usable as a Boolean operand in this checkpoint.

### Production comparison

Pinned SCPF `bd9f4a4749c72be115eec78637ebf75667770cb1` uses scalar
Shape Boolean operands and applied feature selections (section 9).
No public parity behavior changes in this checkpoint; the internal
CBPF plan role is not a new SCPF API. General body-set consumption,
stable member selectors, multi-target operations, independent cloning
and occurrence patterns remain separately reviewed extensions.

### Subsequent consumer checkpoint (not part of S154)

#483 now has five passing focused CAD cases (49026984261), including
a shell-floor annular join, 4→6→2→6→4 mounting posts, wall and height
edits, bores ending at the floor and final saved reopen. The existing
applied operation route is feasible. A static Combine list is not
associative on count growth. The disjoint join policy remains open;
do not infer connectivity from a body name or from a closed flag.

SolidCraft 0.61.0's `BodyFigures.kernel.shells` is a topology shell
count, not a documented connected-solid count (an enclosed void
can contribute another shell). Do not use shell count as a generic
connectivity rule or parse every warning as a hard failure. The
pinned `RectangularPatternParams.join` means join body-pattern
copies where they touch each other, not consume an unrelated
receiver. It does not solve #483's complete participant membership.
No new geometry classifier is proposed.

Do not implement #483 by silently replacing all body patterns with
applied repeats. A later change must establish equivalent semantics
for a single unshared eligible tool, exact owner/receiver, authored
frame, no independent use and the actual kernel rebuild policy.
Keep generic group consumption and member identity review separate.


## 14. Next bounded P3 capability — ordinary pattern as a Boolean tool

Proposed public extension for review after S154. Prioritize #483 over
specialized cut/fillet groups. Keep the existing Shape API and neutral
BooleanIR/BodyPatternIR serialization; no separate public selector:

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 5)
seed = Cylinder(d=4, h=8).move(x=-20, y=-5, z=5.5)
posts = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
model = plate + posts
```

The measured alternative in #995 proves the required associative count,
pitch, dimension and reopen behavior through an applied repeat. Start with
one exact unshared independent cylinder tool and same-owner solid receiver;
then a direct face-attached single-region extrusion (the annular Raspberry
Pi mounting post). Keep the actual user-authored pattern and Boolean in IR.
In SolidCraft lower one tool seed as a direct material operation followed
by one existing original-inclusive feature pattern. Do not construct a
list of independent bodies and freeze the Combine participant names.
Preserve existing unshared operand detection, source and result ownership,
symbolic dimensions, placements and supported alignment/reversal. A named
or independently reused seed or pattern, cross-owner dependency, unsupported
source family, independent tool-set presentation, or unsupported pattern
mode must remain explicit refusal until separately established. No new
body-set registry, geometry classifier, public group type, or fallback
on a failed kernel command. Other ordinary pattern uses remain terminal.

Clarify the disjoint case against actual public contracts, not a new
kernel responsibility. Current booleans.union explicitly supports
connected unions producing one solid and does not establish arbitrary
disconnected unions. Current booleans.cut removes material where it
overlaps and already includes an unchanged-cut example. The observed
disjoint applied join warning and nonintersecting-cut warning are not
evidence of a new required CBPF geometry validation algorithm. Preserve
these documented limitations, let SolidCraft judge the actual Boolean,
and retain its diagnostics. Do not claim a disconnected joined result
is supported or infer connectivity from a body name, closed flag or
shell count. No additional CBPF connectivity rule is proposed. Compare
the existing ordinary command behavior to the bounded applied route
before asserting equivalence beyond connected material.

Acceptance: independent join/cut volumes and axes, exact command plan
with one receiver-bound seed and one repeat, no surviving independent
tool bodies, count one/growth/shrink, pitch/height edits and saved
reopen. Attached annulus includes measured floor/wall edits and bore
depth. Source-only negative tests for shared/independent operands,
presentation, wrong owner, unsupported source and modes; retain all
existing terminal restrictions outside this bounded right-hand Boolean
case. Add an executable API/CHANGELOG example and explain scope.
Treat arbitrary multi-targets, text body sets, member selection and
occurrence ownership as separate P3 steps. No implementation authorized
by this design note.

### Implementation review of the next checkpoint

The existing planner already has the required command emission and feature
identity binding. In `plan_boolean`, a right-hand independent pattern
currently enters `_apply`, realizes separate bodies, then reaches the
terminal operand rejection. A bounded alternative belongs before that
realization: validate the exact original right-hand intent, apply its
seed to the already realized left receiver, and emit the existing pattern
command referencing that observed seed feature. Reuse the parameter
mapping in `plan_pattern` rather than implementing a second pitch/count
translator. Only the small shared emission needs extracting if required.
Do not construct a fictitious authored Boolean or change IR object identity.
The internal seed needs the existing `pattern_source` observation; the
ordinary Boolean as a whole is not thereby eligible as a new explicit
feature selector, named feature or suppression switch. Such requests need
their own review because one authored operation has two command indices.

`_CopyPlan.seen` is a visited-node set, not evidence that a seed has
one authored consumer. `is_copy_dependency` only detects an explicit
copy. Review actual authored root and dependency edges before bypassing
independent tool realization. Keep that check in the existing planner,
not the execution ledger. Include independently listed roots, repeat
use of the same pattern or seed in another operation, references,
annotations and placement dependencies. Do not prohibit unrelated
ordinary reuse of immutable operands. A conservative first slice can
reject an unproven sharing case without building a general ownership
framework. Start with the measured start-aligned rectangular layout;
other alignment, reversal and pattern modes require equivalent evidence
before extending support.

One review risk is the temporary seed command's identity: the existing
executor obtains its actual returned feature identity/name. Do not
predict generated names or reconstruct associations from body volumes.
Preserve the same owner-local command and result validation used by
explicit applied repeats. Compare source-only command plans with that
existing form before adding CAD tests of the new ordinary expression.


## 15. S161 architecture reconciliation and next decision

Maintainer direction 2026-12-13 19:34 UTC: park S162 (#1024), retain
accepted S161, and resume the general P3 program. No new milestone,
public spelling, runtime architecture or consumer change is approved
by this review. Read the current DEV plan first. Evidence: accepted
106652d11883b132d99e9063027d40291dba501d, exact archive 4c3f37f4,
permanent 49151924837 and Extended 49152696139. See the [S161 evidence
matrix](solidcraft-composition-coverage-s140.md#11-architecture-reconciliation-at-accepted-s161-2026-12-13).

### Actual architecture at S161

| Existing owner | What it owns | What it does not yet own |
| --- | --- | --- |
| ShapeIR / BodyPatternIR | Authored geometry, relative dependencies, source mode, count and pitch expressions | Public body-set selection or persistent generated-member references |
| PlannedCommand.result_role (S154) | Derived single, terminal_text, terminal_pattern, variable, none roles; role independent of count | Explicit complete-set operand demand, stable member selector |
| ShapeTranslator.plan_model | Scalar prior result indices, root ownership and terminal dependency rejection | Plan-level membership contract for a set consumer |
| ShapeTranslator.validate_pattern_tool_uses (S158–S161) | Read-only material-path and incoming-reference audit for eligible fused tools; includes exact move chain and across component definitions | General group alias/ownership and member lifetime policy |
| Boolean planner _plan_pattern_tool | One exact eligible receiver-bound seed and its observed feature repeat; shared symbolic center composition | Realization and consumption of independent member bodies, arbitrary tool families or general target sets |
| BodyExecution | Owner-local ordered observed tuples, exact live set, separately indexed feature binding, atomic record validation, final surviving roots | Complete-set resolution API; operand() intentionally requires one live body |
| SolidExecutor and validate_transition | Scalar target/tool binding and command-specific observed effects; exact feature and body identity checks | Whole-set command participant binding and all-member owner/effect validation |
| CombineCommand | Two distinct scalar dependencies; wire tools array with one tool | General array binding or replay-aware dynamic membership |
| ComponentIR / OccurrenceIR and assembly executor | Distinct definition and placement; linked occurrences, scoped copy | Occurrence pattern result identity, cross-owner transfer and independent history clone |

These are separate layers and separate identities. No new result
registry, type hierarchy, geometry engine or conversion of a runtime
name into an authored identifier is required. The actual scalar
restriction remains at plan.py, shape.py, solid.py and execution.py.
Changing only frontend Shape or broadening a seed-type guard would
not address it.

### Disposition of the original proposed obligations

| Obligation | Accepted state | Remaining architecture work |
| --- | --- | --- |
| IR-P2-01 / result kind and owner | Partial: S154 distinguishes planned material roles; observed owner-local tuples already existed | Explicit requested result semantics and member stability, including occurrence sets |
| IR-P2-02 / exact member vs whole set | Scalar exact-one resolution and explicit terminal refusal | Whole-set resolution and stable member selection; never first element |
| IR-P2-03 / dynamic membership | Bounded original-inclusive body/feature repeat and symbolic count; no general reference to generated member | Fixed vs count-driven vs topology-derived identities and replay behavior |
| IR-P2-04 / placement and identity | Linked occurrence and same-owner copy, independently posed | Cross-owner frames, occurrence patterns and independent clone |
| IR-P2-05 / explicit participants and effects | Scalar operations; selected bounded material repeat | Multi-target cut, exact allowed split/consume effects and foreign/unrelated target rejection |
| IR-P2-06 / ledger validation | Existing tuple/live validation and S154 planned roles | Validate complete requested sets and all-member effects at the existing boundary, not a second ledger |
| IR-P2-07 / saved replay | S158–S161 edit and reopen one receiver through count growth/shrink; original stand-alone sets still terminal | Surviving/generated member identity and missing-reference behavior, not merely correct initial body count |

### Evaluate current specialized lowering

Keep the accepted S158–S161 route. It is an optimization with a
strict semantic precondition: one exclusive ordinary tool intent,
one receiver, one eligible material feature, no separate observable
tool identity. Its exact authored Boolean and pattern remain in IR.
It is appropriate where observed geometry and saved replay are
equivalent; it must not be used to fake a body-set operation.
The #995 static Combine experiment remains decisive: count 3→4
left a separate fourth body and unchanged three-station receiver,
without an error. Replacing a scalar tool with a list of initially
observed body names is therefore insufficient for editable sets.
Similarly, a closed named body does not establish connected material.
The geometry kernel remains the authority.

No need to revert or generalize these accepted code paths before
the actual set contract is decided. S162, additional primitive
families, non-default alignment and other per-seed extensions are
parked. Keep their evidence, not their order, as inputs.

### Evidence that bears on the generic design

The following actual upstream functions were re-read at the pinned
4779e45a4 revision. They establish upstream behavior, not CBPF parity.

- [Pattern member names](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L6019-L6055):
  explicit names Copy2, Custom3, Custom4 retain physical stations
  through count 4→2, save/reopen, then 4. Absent names remain stored.
  This motivates logical original/copy identity; it does not authorize
  exposing arbitrary observed body names as neutral references.
- [Nested body pattern](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L8527-L8585):
  a circular pattern selecting the prior rectangular feature copies all
  four bodies and produces eight exact stations; separate join=true
  example produces two disjoint joined sides. Also a member omission
  selects a particular copy. The first example is fixed-count; the
  actual dynamic count and downstream-reference semantics still need
  focused measurement. It is a useful candidate for a first generic
  whole-set operation, not the existing single-receiver feature repeat.
- [Occurrence pattern](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1236-L1287):
  count 2→4→2→4 retains the first-copy occurrence ID; centers
  0/30/60/90 and saved reopen to count 3. Definition membership and
  placement must not be treated as independent body histories.
- [Exact participants](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L436-L470):
  cut A/B, consume A, B=210 and untouched C=250; automatic participants
  also cut C to 210. CBPF should require exact participants, not an
  implicit scene-wide cut.
- [Cross-owner body copy](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs#L43-L83):
  six owner/rotation cases, +5 world X, source unchanged, independent
  copy volume 6000, exact feature owner and reopened bounds.
- [Independent component clone](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L254-L278):
  independent generated parameter names and volumes 16→36 vs 16→64.
  Do not change Component.copy's linked behavior to implement clone.

### Proposed order, not new numbered steps

1. **P3a remaining result/operand contract:** reconcile S154 roles
   with the existing ordered live tuple. Define scalar, complete-set
   and exact-member demands separately from planned result kind.
   A complete-set request cannot silently filter consumed members;
   an absent result and an empty result differ. Preserve existing
   scalar variable-result behavior and all deliberate terminal
   refusals. Do not add a generic execution API in isolation; bind
   its first real caller only after the next checkpoint's feasibility
   review. Existing A1–A10 tests are design input, not a request to
   duplicate the existing scalar ledger tests.
2. **P3b body-set replay and member identity:** use an independent
   primitive body pattern as a first generic source, not a consumer
   model. Review the upstream feature-based nested body pattern as a
   possible complete-set consumer. Compare fixed set and editable
   set (growth and shrink), including count one. Verify whether
   downstream move/rotate and nested repeat use logical membership
   or snapshot names; do not promise a dynamic move before the
   actual command supports it. Define a logical selector only after
   persistent original/copy mapping is established. Keep generated
   text and topology-derived sets separate.
3. **P3c material participant effects:** one explicit finite same-owner
   participant set, then consumption/split policy. Validate exact
   affected and unaffected bodies, old/new identity, no stale result,
   and root inventory. Define whether a consumed member is removed
   from the authored result or makes a dependent reference invalid.
   Dynamic replay is a separate acceptance obligation from fixed
   multi-target application. Retain the single-receiver fast path.
4. **P3d assembly result/ownership:** linked occurrence pattern first
   (definition vs occurrence result, count-driven membership and pose),
   then cross-owner copy with explicit source/destination frames,
   then independent clone with separate parameter ownership. Keep
   these distinct; the existing linked copy behavior is not a clone.
5. Review remaining P3 obligations and decide the boundary before P4
   pattern distance/extent. P2 public sketch authoring remains a
   parallel design decision under #957, not silently closed.

### First test-first review: complete sets and replay

| Case | Expected independent observation |
| --- | --- |
| G01 | A live tuple (A,B,C) requested as complete set returns all three in recorded order. Equal-valued bodies are not interchangeable. |
| G02 | A consumed B in that tuple causes complete-set refusal before new CAD execution, without ledger mutation. A missing prior index is distinct from an absent optional operand. |
| G03 | Existing scalar demand on a terminal pattern at count one refuses; a one-body variable ordinary result retains its current scalar behavior. |
| G04 | Duplicate and foreign handles and a partially consumed set refuse; no global body search, no first-element fallback. |
| G05 | Original-inclusive rectangular 2×2 boxes centered at (20,5), (30,5), (20,15), (30,15), side 6, volume 216 each. Prior whole pattern repeated around Z at 180° yields eight unique centers, total volume 1728. This is the upstream fixed witness. |
| G06 | Extend first pattern X count 2→3→1→2, retain Y count 2 and repeat count 2. Expected bodies 8→12→4→8, total volumes 1728→2592→864→1728; centers from original grid and its 180° rotation. Verify saved reopening in every state and no unselected body changes. A direct command probe must establish this before any public implementation. |
| G07 | An unrelated independent sentinel body stays unchanged. Source members and copies must remain distinguishable; no arbitrary body-order selection or fusion. |
| G08 | Change original box dimensions (e.g. side 6→7), pitch and both counts independently; verify each body volume/bounds, total volume and retained feature/owner association. |
| G09 | Where a member selector is feasible, original/copy logical slot survives count shrink and reopen; removed slot refuses or remains explicitly dormant according to a reviewed contract, never retargets a different body. |
| G10 | Compare candidate whole-set transform with fresh build and saved grow/shrink. If engine binds only initial names, record limitation rather than claiming editable whole-set transformation. |

First measure the G05/G06/G07 behavior on the pinned engine and
review its feature binding and response shape. Then choose the
smallest existing public operation that can express the actual set
contract. No public syntax or step allocation is approved in this
note. No new tests executed in this reconciliation; planned cases
are not results. The accepted primary report and previously executed
research remain separate evidence.


## 16. P3a/P3b implementation evidence and replay boundaries (2026-12-13)

Maintainer continuation at 20:02 UTC: develop the general result and
operand contract, not another primitive-specific feature. Accepted
baseline remains S161; S162 remains parked. The first implementation
candidate is [#1027](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1027),
with its [change and review record](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-complete-set-contract/docs/notes/research/p3-complete-set-contract.md).
This is an isolated draft; no new numbered milestone or acceptance.

| Earlier test obligation | Actual observation | Disposition |
| --- | --- | --- |
| G01–G04 | #1027 source 49157793545: 1871 unit, 479 scripted integration, seven architecture tests; 21 new cases. After producer/seed ownership audit, 49158425327: 1878 unit, 479 integration, seven architecture tests; 28 new cases. | Candidate implements complete ordered live tuple demand, missing/empty/partial/foreign rejection, exact effect validation, scalar refusal and exclusive authored identity. |
| G05–G08 | Direct #1026 49154741719: two cases passed, initial 2x2 and 1x1; count, pitch, size, all physical stations, sentinel and saved reopening. Candidate #1027 49157984771: seven cases passed, including two neutral and one public complete-set case and four unchanged scalar/body/applied controls. | Feature-based replay follows changing membership. This is measured candidate behavior, not accepted S161 support. |
| G09 | Direct #1026 49155824826 failed its separate persistent-name expectation at station (-20,-5,3): Seed (5) became Seed (5) (2). Geometry assertions had passed. | Observed generated body names cannot be persistent authored member selectors. Keep failing probe; do not claim individual member identity. |
| G10 | Direct #1026 49158221497: fixed-membership move passed through pitch, size and lift edits and reopening. Dynamic case failed on count 2x2→3x2: parameter edit reported no errors, but new bodies at (44,5,3) and (44,15,3) remained unmoved instead of z=28. | A list of initially observed names is not a dynamic whole-set operand. Retain failing independent oracle. Do not implement editable set Move or Rotate using a snapshot list. |

### Separate four dimensions of a result contract

| Dimension | Required distinction |
| --- | --- |
| Authored result | One prior operation/result node in the neutral model; not a CAD name or an observed order. |
| Requested operand | Single live body, complete ordered live result, or an exact logical member (the last remains unimplemented). Count one does not turn a planned set into a scalar. |
| Replay binding | For a count-driven set, a durable producer feature reference that follows changing membership, if supported by that particular CAD operation. A body-name list is only an initial observation; fixed membership needs its own proof. |
| Observed effects | Retain, create, consume or split exact members; require complete requested results, no foreign changes, no stale references, and a complete final root inventory. |

The #1027 candidate reuses BodyExecution.operands(index), the
existing PlannedCommand result classification and a distinct target
demand. PatternCommand binds the observed producer feature, with the
complete live member tuple used only for initial effect validation.
The prior set's handles move to the new result tuple together with
its new copies; this is ledger ownership transfer, not physical
deletion. The scalar execution path and prior fused ordinary cylinder
tool path are unchanged. Reuse the material path/incoming-reference
audit for the exclusive producer and seed; reject independent roots,
copies, nonmaterial references and cross-owner use before execution.
The candidate deliberately permits only the measured root-owner
ordinary rectangular producer followed by an ordinary two-copy
full-turn circular repeat about Z. It adds no new public method,
neutral node, second ledger or persistent member registry. It does
not authorize arbitrary set composition or a consumer migration.

Existing result handles are owner-local observations, not persistent
body IDs. The ledger currently cannot distinguish an old result
version from a later body reusing its name. Static authored
dependency availability prevents reuse of the consumed result in
the first caller, but more general topology-derived sets and
split/consume semantics require a reviewed lifetime contract.
Do not globally change scalar identity semantics during this slice.

### Upstream identity and replay evidence

Pinned SolidCraft [PatternCircularParams and MoveParams](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/features.rs#L1509-L1690):
the repeat accepts an explicit prior feature selector; Move accepts
body names, not an arbitrary producer-result selection. This is
consistent with the measured growth failure, not a missing CBPF flag.

[Pattern member catalogue](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval_pattern_members.rs)
uses stable omission keys for body sources (body and placement path),
profiles and sketch points. This supports a pattern's own member
exclusion mechanism; it is not evidence that a subsequent material
operation or transform can select a generated member by that key.
[Body-name templates](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/format/v77/pattern-feature-body-names.rs)
use copy and per-copy body indices, not a demonstrated persistent
logical member identity across changing source cardinality.
[BodyFeatures and DocumentBody](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/inspect.rs#L352-L379)
provide observed names and producing/history feature IDs, not a
complete persistent generated-slot reference for downstream commands.
Do not infer member identity from display geometry, name order,
or an initial list of measured centers.

### Review before the next implementation milestone

Propose a single architecture-led milestone: complete-set operand
and producer replay. Retain the exact first measured caller;
review the complete-set contract and its limitations before numbering
or merging #1027. Add normative SPEC/BKS/VER and public method
documentation only for the approved scope, run complete exact-head
acceptance, then permanent and immutable archive. Do not reuse the
parked S162 implementation or silently skip/reassign its number.

P3b individual member selection and editable set transforms remain
open. Do not block the first whole-set replay contract on an
unavailable persistent member selector. After it is accepted, P3c
should first establish exact fixed same-owner material participants
and consume/split effects independently of a pattern. Compare a
selected set of two targets and a separate sentinel; verify actual
changed, retained, created and removed bodies and saved replay.
Separate fixed participants from count-driven membership. Do not
expand public Boolean operands to a body list until the neutral
ownership and lifetime contracts are reviewed. Component/occurrence
membership and cross-owner operations remain P3d. No additional
consumer-specific pattern expansion is an active priority.


### Final focused candidate evidence (2026-12-13)

PR #1027, commit `564e7007a6ed16dd4f9c2a324d86cfec2cbf7a47`: run 49158645668 passed 8/8 focused SolidCraft cases in 33.6 s. The additional case verifies two independent complete-set producers with equal-sized members, distinct observed producer feature identities, separate count edits and save/reopen. Source run 49158425327 passed 1878 unit tests (+28), 479 integration tests and 7 architecture tests. The candidate remains draft; these are focused checks, not full acceptance. The stable-member-name and dynamic Move failures in #1026 remain open architecture boundaries.


## 17. P3c independent feasibility: fixed participants and changing material results

Research PR #1026, commit `148b8e0422480b9e5eb6c03e6e93ebaf984d7f31`,
focused run 49159348712: four cases passed (34.6 s). No product
implementation, public participant syntax or new numbered step is
included.

| Direct pinned-engine observation | Result |
| --- | --- |
| Explicit participants A and B; all three bodies intersect separate profiles | A fully consumed, B cut to 210 mm³, C unchanged at 250 mm³ |
| Implicit participation, same geometry | A consumed, B and C each cut to 210 mm³ |
| Mixed split/consume | A splits into two closed 100 mm³ bodies, B is consumed, intersecting sentinel remains 250 mm³ |
| Complete consumption | Both selected bodies disappear, intersecting sentinel remains 250 mm³ |

The initial response lists were checked against actual independent
measurement: created, changed and removed bodies match the selected
effects; the unrelated sentinel is neither changed nor consumed.
All four cases use the same saved cut-depth edits 10→5→10→2→10,
analytic bounds and volumes, and reopening at every edit. At partial
depth the earlier selected bodies are present again; at full depth
they split or disappear. The feature identity remains stable.
The initial all-consumed material result is valid and empty, not
an absent or invalid producer reference.

### Consequences for the subsequent material contract review

- Distinguish *selection* (explicit authored receiver roots), *effect*
  (changed, retained, created, removed bodies) and *result* (the
  complete live result of that operation). An intersecting unrelated
  root must never become an implicit receiver in CBPF.
- Keep fixed participant replay distinct from editable membership:
  these experiments use the same two independent input roots at the
  cut's timeline position. They do not prove that a body list obtained
  from an earlier count-driven pattern follows membership changes.
  The failed dynamic Move is a counterexample to that assumption.
- Permit an empty material result in the reviewed result contract,
  while a subsequent operation requiring nonempty live operands
  must reject it explicitly. A missing result and a valid empty
  result must remain distinguishable.
- A split can change result cardinality without creating an authored
  independent root. New handles belong to the result's owner. A
  consumed result can reappear when saved inputs change; do not
  treat generated names or a prior execution's handles as persistent
  authored references.
- Before a generic participant operation is introduced, review
  result lifetime/transfer semantics, effect completeness and
  provenance of split members. The complete-set repeat candidate
  keeps its narrower exclusive producer contract and remains draft.
  No dynamic Move workaround or material API has been introduced.

These results supplement, rather than replace, the retained failing
persistent-name and dynamic Move probes. They establish the next
architectural evidence, not full acceptance of the research branch.


## 18. Proposed result lifetime contract before multi-participant material operations

Design review only. The first complete-set repeat candidate remains bounded
to the exclusive producer path in #1027. The following proposal does not
authorize a new public operand, step number, or modification of existing
accepted scalar behavior.

### Current implementation boundary

The generic ledger in `src/cbpf/backend/core/execution.py` stores ordered
result tuples, a set of currently live opaque handles, and feature bindings
by operation index. The current `operand`, `operands` and `final` methods
test live handle membership; they do not prove which operation currently
owns that handle. The planner's `_available` check excludes consumed
indices, except for nonconsuming copy and mirror, and the complete-set
candidate adds the exclusive authored-use preflight. Those restrictions
are useful and should remain, but are not a general lifetime model.

For example, after recording result 0 = (A, B), then result 1 =
(A, B, C, D) consuming (A, B), the current ledger still resolves result 0
as a complete operand, because A and B remain live. A removed handle can
also be observed again later under the same name. Neither fact proves
that the earlier authored result is still available. The feature produced
by operation 0 can remain a valid history reference while its body
result has been transferred to operation 1.

### Proposed internal representation

Retain the existing owner-local BodyExecution ledger and operation indices.
Consider replacing its live-handle set with a handle-to-current-result-index
mapping, deriving the live-handle view from its keys. This is a replacement
of the ledger's membership representation, not a second registry or a
persistent body ID. Keep the ordered result tuples for the exact result
at each operation. Resolve a complete operand only when every tuple member
is still owned by that result index; reject missing, empty, partially
transferred and stale results before binding a CAD command. The first
material slice should consume entire explicitly selected prior results.
An individual member, a partially surviving result and a persistent
topology selector remain separate, unapproved capabilities.

For an operation that replaces its inputs, transfer ownership of every
retained handle, add genuinely new handles and retire physically removed
handles. For a nonconsuming copy or mirror, keep source ownership and
record new members under the new result. Validate the entire transition
before mutating the ledger. A rejected CAD response does not imply the
CAD model rolled back; report execution failure rather than retrying it.

A material result may be a valid empty tuple with a recorded producer.
A missing index and an empty result are different; an empty result can
be an authored final result but not a nonempty operand. An operation
with no material result (for example an internal removal) must not be
silently equated with an authored empty material result. Preserve the
planned result classification and review empty-root handling explicitly.
Feature references have their own history contract; a transferred body
result does not by itself invalidate its producing feature.

### Test-first obligations for the next design review

| Case | Expected independent observation |
| --- | --- |
| L01 | Record (A,B), transfer both to (A,B,C,D); old complete result refuses, new result resolves all four; the old feature binding remains available. |
| L02 | Record A, remove A, then create a new observed A; old operand and old final root refuse, new result resolves. No persistent name claim. |
| L03 | Consume only B of (A,B,C); earlier complete set refuses. A and C remain physically live; the first material slice must reject such a partial-source request before execution rather than silently filtering the tuple. |
| L04 | Nonconsuming copy of A produces B; both original and copy resolve and are accounted for as distinct roots. |
| L05 | Explicit independent A and B plus sentinel C; selected A is consumed, B retained, C unchanged. New result owns B; neither old A nor old B resolves as the earlier result. |
| L06 | Split A into two and remove B; new result owns exactly the two split bodies, C remains a distinct live root. No persistent per-split member identity claimed. |
| L07 | Consume A and B completely; record a valid empty material result. Nonempty operand demand refuses it; final inventory contains only C. Missing or duplicate root indices are rejected. |
| L08 | Invalid duplicate, unknown consumed or unrelated live handle in a transition fails without changing result ownership or feature bindings. |
| L09 | Reopen and vary saved cut depth so selected bodies disappear and reappear; verify analytic bounds and volumes and exact feature identity. A prior execution's observed body handles are not persistent authored references. |
| L10 | Two owner-local ledgers may observe equal handle values; neither is evidence of ownership in the other owner. Reject cross-owner participation in planning. |

L01/L02 are currently known gaps by source inspection, not executed test
failures. L03–L10 define proposed acceptance criteria, not completed tests.
Before changing existing scalar resolution, review all current copy, mirror,
attachment, topology and feature dependencies against the new ownership
rules. Preserve existing independent expected results and measure the
single-receiver path; do not broaden the first complete-set repeat to
all material/transform operations.

### Material participant boundary

The explicit fixed-participant cut probes in #1026 show that participant
selection, observed material effects and result ownership are distinct.
For a first bounded material application, require two explicitly authored
same-owner single-body results, one finite cut feature and independent
unchanged roots. With selected handles P, live owner inventory L,
completed other groups O, created bodies N, removed bodies R and changed
bodies H, proposed adapter checks include:

- P is nonempty, unique and a subset of L, disjoint from O.
- R and H are disjoint subsets of P; N is disjoint from L and O.
- The observed document inventory equals (L minus R) union O union N,
  within the fresh-model execution scope.
- The new owner-local result comprises retained selected bodies and
  declared new bodies; unrelated roots are never transferred.
- Actual retained/changed/split effects must match independent geometry
  evidence. The response list alone cannot prove the correct cut.

This is not a dynamic membership contract. The upstream fixed-participant
command uses names at its timeline position. A producer feature selection
that follows parameter-driven membership would require separate evidence.
An initially empty result that becomes nonempty on saved replay does not
make body names persistent across executions.

The exact-inventory correction for #1027 is independent of this proposal.
Keep S161 active and S162 parked. Review and accept the bounded first
complete-set scope before implementing a dependent material milestone.


## 19. Proposed acceptance scope for the first complete-set milestone

This is a review proposal, not a normative specification or an assigned
step. S161 remains the accepted baseline and the existing S162 branch
remains parked. Do not silently reuse its step number.

### Proposed external contract

Keep the existing Shape API and neutral BodyPatternIR. An ordinary
rectangular body pattern may be used directly as the operand of an
ordinary circular pattern of exactly two original-inclusive positions,
360 degrees, about the root Z axis, with start alignment and no reversal
or omission. The complete original set and its 180-degree copies remain
distinct bodies. Editable source counts and pitch regenerate the set
through the producing feature. A source set currently containing one
body remains a set; a scalar operation cannot consume it.

The prior ordinary rectangular pattern and its source must be used
exclusively in this chain. Other independently authored roots remain
independent. Explicit applied-feature selection, a named or annotated
set, component-local set consumption, member selection, arbitrary further
operations, transforms of editable sets and general multi-body material
operations remain outside this milestone. No new public class, method
signature, backend-dependent IR field or consumer migration.

Review the scope of already supported rectangular producer alignments and
planes against measured evidence: the original direct, neutral and public
witnesses use XY/start. Do not claim that every producer mode or every
seed history has been measured. A symmetric cube verifies stations,
cardinality and volume but cannot establish orientation of each member.
The independent asymmetric cut-seed witness added to #1027 checks the
actual rotated hole offset as well as bounds and volume.

### Controlled document changes after scope approval

| Existing owner | Proposed change |
| --- | --- |
| `docs/dhf/specifications/features/solid-patterns.yml` | Keep SPEC-SOLPAT-BODY's terminal ordinary-body policy with one explicitly linked exception for the bounded complete-set repeat. Add proposed SPEC-SOLPAT-COMPLETE-SET defining authored original-inclusive membership, exact producer and saved replay. |
| `docs/dhf/specifications/backends/solidcraft/solid-patterns.yml` | Add proposed BKS-SC-SOLPAT-COMPLETE-SET: bind the observed rectangular producer feature, not generated body names; validate exact effect inventory, same-owner exclusive use and the initial independent expected count. |
| `docs/dhf/verification/features/solid-patterns.yml` | Add proposed verification clauses for operand demand and scope, transition validation, neutral replay and the public authoring example. Preserve VER-SOLPAT-TERMINAL-BODY's existing Move refusal. |
| `api/modeling/features/shape-circular-pattern.yml` | Explain the ordinary set-repeat exception, distinguish it from the explicit applied source selector and add a compact executable usage example. Do not change signature, types or the explicit applied-feature eligibility rules. |
| `api/modeling/features/shape-rectangular-pattern.yml` | Explain that a standalone body grid is still terminal for scalar operations and link the bounded ordinary circular continuation. |
| `tests/qualification.yml` and existing test functions | Keep the current independent candidate tests and link the accepted clauses to unique TEST IDs once the milestone is approved. Add no redundant test simply to increase a suite total. |

The initial example is ordinary Python modeling:

~~~python
from cbpf import Box, Parameter

nx = Parameter("nx_count", 1)
seed = Box(6, 6, 6).move(x=20, y=5)
grid = seed.rectangular_pattern(count=(nx, 2), spacing=(10, 10))
model = grid.circular_pattern(count=2, angle=360)
~~~

The example begins with four bodies and grows to twelve when nx changes
from one to three. With pitch fixed at ten, the original grid centers and
their signed XY counterparts determine the expected stations independently
of command serialization. No generated name is promised as a stable
member reference. This example is not an accepted S161 capability.

### Required acceptance review

- Compare the public contract against a pinned production Forge revision;
  do not infer parity from shared method names.
- Confirm the exact approved scope, step allocation and current DEV base.
- Run the full source and measured primary acceptance on the exact
  Ready head, not just the focused draft selection.
- Use only the existing owner-authorized merge policy and verify permanent
  acceptance and exact immutable snapshot before a dependent milestone.
- Keep the failed generated-name and dynamic Move research observations.
  The broader result lifetime and material participant proposal in
  section 18 remains separate from this first replay milestone.

No production Forge, stable lane, archived source or active milestone
change is made by this design review.


### Pinned production Forge comparison

Production repository identity 1470307101 now resolves to
`brainboxemb/lib.py.cad.scpf`. Reviewed main at
`0baee90cba948910821673293c2c58b8c58673f5` (read-only).
[Public Shape methods](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/shape.py)
require an explicit feature argument for rectangular and circular pattern.
[Frontend validation](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/patterns.py)
requires a Shape or nonempty Shape sequence already applied to the
receiver; None is not a whole-body selector. Its
[neutral normalizer](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/ir/normalizers/features.py)
preserves explicit authored feature references, and the
[SolidCraft lowering](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/backends/solidcraft/features.py)
emits feature-source arrays. Its rectangular-slot and circular-Hole
reference models both supply a prior applied feature.

| Comparison | Disposition |
| --- | --- |
| Exact prior applied-feature selection and editable history | Preserve existing CBPF support; not changed by the complete-set candidate. |
| Ordinary body pattern without a feature argument | Existing CBPF capability, not a production Forge parity claim. |
| Ordinary nested complete-set replay | CBPF extension; same upstream command family is not evidence of production public support. |
| Count/spacing/axis and alignment signatures | Existing differences remain: production count/count2 and left/center/right vocabulary are not rewritten. |
| Member selection and general multi-body results | Not established by these production methods; remain separately reviewed architecture questions. |

This is a pinned source comparison, not a new execution result for
production Forge. No production source, release or configuration changed.


## 20. Reviewed result inventory, orientation and material replay evidence

### Complete-set candidate

PR #1027 at `36e722b9d1d0635b83f21d7e90872e81ea7d0468`,
[focused run 49161625807](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49161625807):
1880 unit tests, 479 source integration tests, seven architecture tests
and ten measured SolidCraft cases passed (755 measured cases deselected).
The full acceptance gate has not run.

The review correction requires exact reported document inventory:
live handles plus completed independent-group handles plus declared
created handles. A subset comparison was insufficient; both an omitted
completed handle and an undeclared extra handle now fail independent
response-validation cases.

The new asymmetric cut-seed checks verify the center, bounds, independent
volume and off-center bore position of every member of the original set
and its 180-degree copy, including edited source count, pitch, bore diameter
and save/reopen. Both the XY/start producer and a vertical XZ producer
with reversed X/start and Z/end pass. This supplements the independent
cube and public authoring witnesses; it does not establish all planes,
alignments, seed histories or arbitrary continuation.

### Material participant feasibility

Research-only PR #1026 at `41ebe5ed47a0998026997e338e2a103c7bee394a`,
[run 49161155303](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49161155303):
five measured cases passed. The added all-consumed case removes the
sentinel entirely: the model really has zero bodies, saves and reopens
in that state, restores its two bodies at depths five and two, and
returns to zero at depth ten.

At `d5f24da28055c59c210323a773b45ea60d537d8b`,
[run 49161504023](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49161504023):
nine measured cases passed, including explicit `targets` variants of
fixed two-body selection, split/consume, complete selected consumption
with sentinel and completely empty model. Existing explicit
`participants` and implicit-scope controls remain unchanged. The
existing CBPF extrusion command already uses `targets`; the pinned
SolidCraft ExtrudeParams schema exposes both fields, and its extrude
handler records the explicit target list. Fixed material scope therefore
does not by itself require a new wire command or protocol.

### Dynamic material scope counterexample

Research-only PR #1026 at `d103fef8ab983e6c20ae14ed277ea31d88dddebe`,
[run 49161731465](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49161731465):
static checks passed, the single measured research case failed on its
independent geometry assertion.

Cut the explicit initial members of a two-by-two pattern of six-mm cubes.
The cutting profile also intersects an independently authored sentinel.
At pitch 12, cut depth 2 and edited first count 3, the added member centers
(44,5) and (44,15) retained volume 216 mm³ and minimum Z=0 instead of
the required 144 mm³ and minimum Z=2. The observed assertion records
the actual member names and parameter values. The test and failure
remain in the research branch; the acceptance inventory is unchanged.

This is a material-operation counterexample separate from the earlier
dynamic Move failure. A frozen target-name list is not an editable
complete-set operand. The explicit two-root material slice may be
reviewed independently of dynamic membership, but neither an implicit
all-intersecting scope nor a generated-name snapshot is a substitute for
an exact authored dynamic producer selection.

### Disposition

- P3a/P3b: bounded complete-set candidate has green focused evidence,
  not accepted product behavior. Member identity and broader ownership
  transfer remain open.
- P3c: fixed explicit selection and empty/split material effects have
  measured feasibility. Dynamic selection by initial target list is
  disproved. The lifetime proposal in section 18 is not implemented.
- P3d: component and occurrence ownership remains unimplemented.
- S161 stays active and S162 stays parked. Scope/step approval,
  normative specification and verification linkage, full Ready
  acceptance, owner-authorized merge and permanent/archive evidence
  are still required.


## 21. Result lifetime implementation review and completed-group evidence (2026-12-14)

The accepted S161 ledger was exercised directly in research PR #1026,
commit `8ae8a1d8396b8beafd66ca1b2adcf24dc1c8207f`, run
[49228347631](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49228347631).
Static checks passed; the first lifetime oracle failed because
`operand(0)` returns the retained handle A even after operation 1
consumed and returned A. The current final root and both feature
references had passed before this assertion. The other cases were
not reached in the fail-fast run. This confirms a ledger-level gap,
not a demonstrated failure of the exclusive complete-set plan or
a reported consumer model. Keep the failed test in the research PR.

### Existing dependency review

| Execution path | Required behavior for the proposed lifetime contract |
| --- | --- |
| Ordinary receiver-bound feature, rigid placement, rename | Transfer current body ownership to the resulting command index, even when the physical name is unchanged. |
| CopyBodyCommand and MirrorCommand | Nonconsuming result: the source remains current until explicitly consumed; new handles belong to the new result. |
| RemoveCommand after mirror | Retire the source result, not the independent mirror result. Preserve the existing narrowly allowed rebuild observation on that mirror. |
| AttachmentPlan.support | Read a distinct current support without transferring it. The aligned child transfers its own result; the support stays available until its explicit material operation. |
| CombineCommand and primitive applied material operations | Transfer all retained/created outputs; consumed inputs no longer identify current results. Preserve variable-cardinality and existing scalar restrictions. |
| Feature pattern and feature mirror sources | Resolve historical feature bindings separately. An earlier feature may remain a valid selector after its body result transfers. |
| Earlier-root sketch projection | Retain the exact source sketch/boundary evidence recorded by index. This is not a request for the old material body handle. |
| Named edge and shell topology observations | Preserve the exact historical observation and receiver lineage; do not resolve the historical operation as a live body. |
| Component groups and linked occurrences | Keep independent owner-local execution scopes. A completed group's inventory is document-wide validation evidence, not a local operand. |

The existing `_available` planner guard is useful but cannot prove
ownership for every adapter transition. The proposed replacement of
the live set with a handle-to-current-result-index mapping should be
reviewed with these call sites; the public frontend and IR need no
new body identifier for this internal step. An empty material result
still requires explicit classification distinct from a removal's
no-material result. Do not silently use the new mapping as a
persistent saved-member selector.

### Root group inventory witness

Candidate #1027, commit `39a35a3c8c809f672de61a93effda90b5216415d`,
[run 49228257603](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49228257603):
1880 unit, 479 source integration, seven architecture and 11/11
focused SolidCraft cases passed (755 deselected). A root-owned set
was executed between independent root and component groups,
including already completed groups in the response inventory.
Every unrelated body retained its independent volume and bounds,
component.list membership was exact for the root and both components,
and count 1 to 3 to 1 to 2 survived save/reopen with the exact
producer feature. This is within the root-only candidate; it does
not authorize component-local set consumption.

The candidate remains draft; S161 stays active, S162 parked.
No general lifetime implementation, new step or production Forge
change has been made.


### Concrete review boundary for the internal lifetime change

A proposed minimal representation is the existing ordered operation
history plus a replacement for its live-handle set:

- `_results[index]`: an ordered tuple of handles for a material result,
  including an explicitly valid empty tuple, or None for a planned
  no-material-result command.
- `_live[handle]`: the index that currently owns the observed handle.
  Expose the existing immutable live-handle view from the mapping keys.
- `_features[index]`: retain the existing independent feature-history
  binding.

The data structure is internal to the owner-local execution ledger,
not a new public shape, persistent body ID or second execution registry.
The adapter supplies the no-result classification from the existing
planned result role, rather than inferring it from a zero body count.

For a validated transition at index i, first check the complete
observed and consumed tuples for duplicates, missing consumed handles
and collisions with unrelated current results. Retire the consumed
handles and assign every observed handle to i only after all checks
succeed. A retained physical name therefore gets a new result owner.
A copy or mirror that does not consume its source leaves that source's
mapping unchanged. Partial physical consumption makes the earlier
complete tuple unavailable; the initial material scope must still
refuse partial authored source selection in planning. No silent
filtering or implicit remainder root.

Resolve an operand only if its earlier index exists, has the required
material result/cardinality, and every selected handle still maps to
that exact index. Resolve a final root only if it exists, is a material
result, has not been listed twice, and every member is current at its
index. The resulting union must account for the complete live inventory.
An explicitly empty result can be a root; a no-result command cannot.
Historical feature lookups do not consult the material ownership mapping.

This is a proposed reviewable algorithm, not an implementation.
The acceptance decision must specify whether the internal lifetime
change precedes or is included in the first bounded complete-set
milestone. Do not silently add it to the green candidate, since its
scalar semantics and removal classification must be reviewed together
with the existing dependency paths above. Preserve the active S161
marker and the parked S162 branch.


### Proposed acceptance ordering and review text

Recommendation for review: accept the internal result-lifetime correction
before promoting a new complete-set public behavior. The counterexample
exists in S161 independently of the complete-set candidate. Keep the
candidate and its measured evidence available; do not broaden it to
arbitrary material operations or component-local sets. This is an
ordering proposal, not authorization to allocate or reuse a step number.

Proposed internal checkpoint:

- Current-result identity: an observed handle belongs to exactly one
  current result in its execution owner. Transferring a retained handle,
  or observing a reused handle after removal, does not revalidate the
  earlier result.
- Material versus nonmaterial result: an explicitly valid empty material
  result may be a final root. A removal with no material result cannot
  serve as a final root. A duplicate root index is always invalid.
- Independent feature history: earlier feature bindings remain accessible
  through exact feature indices after their body results transfer.
- Compatibility: preserve copy/mirror, explicit removal, attachments,
  topology selectors, earlier-root sketch projections, and existing
  scalar and variable material response checks. No frontend or IR change.

Verification should exercise actual `BodyExecution` and the existing
executor/plan, not a second model of the implementation. Preserve the
research tests as the independent oracle; include transfer of a complete
tuple, same-handle scalar transfer, reuse, partial loss, empty/no-result
classification, duplicate roots and the nonconsuming control. Run all
existing source tests and measured primary cases on the exact candidate
revision; do not accept solely on a successful isolated ledger test.

After that internal boundary, proposed first set-repeat specification
text for review (not yet a normative SPEC):

> A root-owned, ordinary rectangular body pattern may directly receive
> one ordinary circular repeat with two original-inclusive positions
> across 360 degrees about the root Z axis, using start alignment.
> Preserve the complete original result and the rotated copy of every
> current member as separate bodies. Retain the authored source counts,
> pitch and source dimensions in editable saved history. Independent
> roots and completed component definitions remain unchanged. The
> rectangular producer and its seed require exclusive authored use.
> No named or annotated set, explicit applied-feature selection, set
> member selection, set transform, component-local set consumption or
> further material operation is established by this scope.

Proposed backend requirement: bind the exact earlier rectangular producer
feature; never enumerate body names as the persistent operand. Validate
the initial number of retained and created members and exact document
inventory, reject unrelated effects, and transfer the complete owner-local
result only after validation. The fact that the producer initially has one
body does not make it an eligible scalar operand.

Proposed measured acceptance includes count-one and count-growth/shrink,
both previously measured producer layouts (XY/start and XZ with reversed
X/start and Z/end), asymmetric signed bore offsets, independent equal-size
producers, completed group membership, and saved reopen. The tested
layouts are witnesses of the existing rectangular source domain, not
an assertion of exhaustive plane and alignment combinations. Keep
the previous scalar Move refusal and all negative scope assertions.

No normative files, public signatures, active marker or immutable
snapshots are changed by this proposal.


### Full lifetime oracle and bounded candidate evidence

Research-only #1026 at `bed3e28cd34963f43b3b1ae3e5501cc63bd1dc69`,
[run 49229088201](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49229088201):
static checks passed. The grouped oracle ran all six independent
scenarios before reporting failure, because the draft runner stops on
the first failing test. Five exact failed expectations were reported:
retained-handle old operand, recreated-handle old operand, retained-handle
old final root, recreated-handle old final root, and duplicate empty
root. The independent nonconsuming copy control passed. Current result
and historical feature lookups checked before the individual stale
assertions also passed. All five failures are missing expected
ForgeError diagnostics, not unexpected runtime crashes. The retained
research oracle does not change any accepted test or product source.

Two intermediate research runs stopped at formatting and the required
Given/When/Then test description respectively; both were corrected.
The final diagnostic uses a newline-separated message so the CI log
does not abbreviate the individual failed expectations.

Candidate #1027 at `b5ca49c53789b443287179cb64027539393045ea`,
[run 49228577175](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49228577175):
1884 unit tests, 479 source integration, seven architecture and 11/11
focused SolidCraft cases passed. The earlier rectangular producer name
is now refused, consistent with the previously reviewed unnamed-set
boundary; all four name/appearance combinations pass. A complete primary
draft feedback request was committed separately at `681cf29f`.
This does not change the active milestone or initiate Ready acceptance.


## 22. Internal current-result candidate (2026-12-14)

The maintainer's continuation at 06:45 UTC follows the concrete
internal lifetime proposal in section 21. Prepare a bounded
internal candidate separately from the unaccepted public set-repeat
extension. No numbered milestone or merge is inferred.

The complete-set candidate #1027 at `681cf29f56d69b884df968dad075bc5a81926b23`
passed complete primary draft regression in
[run 49228932586](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49228932586):
1884 unit, 479 source integration, seven architecture, 539 tooling
and 748 measured SolidCraft cases across four workers. This is
complete draft feedback, not an accepted new milestone. Retain the
branch unchanged until the internal lifetime review is resolved.

The independent implementation candidate is
[#1028](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1028),
based on DEV `09f857ded50aa48889cadbf342b8aca71e787ec5`.
The shared BodyExecution live set is replaced by a mapping from
observed handle to current result index. Existing result tuples and
feature history are retained. The existing SolidExecutor planned
result role now distinguishes removal (no material result) from
an explicitly empty material result. No changes to the planner,
frontend, neutral IR, command schema or Mitcad command chain.

The five failed research expectations are retained on #1026 and
reused as individual regression tests on #1028. Additional tests
cover full tuple transfer, partial loss, independent copy,
empty/no-result distinction and atomic rejection. Source run
[49229930716](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49229930716)
on `c688a213bacd93e37d48a2866f60c312dd8e2004` passed 1859 unit
tests (nine additional), 479 source integration tests, seven
architecture tests, lint, formatting, types and API documentation.
The initial formatting-only failure was corrected without changing
assertions. Complete primary draft regression was requested in
`65d7774e7215d92fbe3194e511d7502c0dcc5038`.

The core ledger is shared with Mitcad. Its existing consecutive
single-receiver chain consumes the prior index and retains historical
feature bindings. The active source checks passed; the retired
Mitcad measured integration tests were not run. Do not claim new
measured Mitcad compatibility from SolidCraft results.

S161 stays active, S162 parked, and #1027 remains independent. Review
the complete regression and explicit milestone/merge authorization
before incorporating the complete-set continuation into the revised
ledger. No dependent material implementation is introduced.


### Explicit copy-name template is not a general member reference

The pinned SolidCraft 0.61.0 source at
`4779e45a4dc7e81bded1b43a708281fc55cd3988` provides
`PatternRectangularParams.body_name_template` and separate
`PatternAddress` / `PatternMemberIdentity` for omission. The evaluator's
body name template uses the flattened copy ordinal. This is different
from the semantic placement steps used by saved pattern exclusions.
The measured-body and target-selection commands do not establish an
arbitrary downstream operand using those placement addresses.

Research #1026 at `b380aff63e99c9cfa81c6a70fa29866e8f635300`,
[run 49230382397](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49230382397),
passed static checks and the one-axis explicit template control.
The two-axis case independently verified the actual geometry and
producer identity but failed persistent station names on second-axis
growth from two to three at first count three and pitch fourteen:

| Logical station | Previous name | Observed name |
| --- | --- | --- |
| (1,0) | Grid_2 | Grid_3 |
| (1,1) | Grid_3 | Grid_4 |
| (2,0) | Grid_4 | Grid_6 |
| (2,1) | Grid_5 | Grid_7 |

The one-axis case passed growth, shrink, restoration, pitch edits
and saved reopening. This is limited evidence, not a general
persistent member contract. The two-axis failure is retained, in
addition to the earlier default-name, dynamic Move and dynamic
material-selection failures. The first formatting-only failure
was corrected without changing the research expectation.

Consequence: do not introduce a general CBPF member selector based
on template names or the current linear index. Saved omission
addresses may support their own exact semantic operation; they do
not demonstrate that downstream arbitrary body targets can bind
to those addresses. No product implementation or new API.


### Operation-specific saved omission address: positive control

Research #1026 at `efe861f6bff88d787855c91fe86c17f6748e18ce`,
[run 49230823008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49230823008)
passed both direct SolidCraft cases. Starting from a 2x2 grid, the
authoring ordinal 3 (logical station 1,0) was omitted independently
using `skip: [3]` and `skip_members: [[3,0,0]]`. Both saved operations
preserved the same logical omission through pitch edits, growth of both
counts, removal of the station, regrowth and reopening. The exact
expected station set, closed bodies, bounds and volumes were checked
independently of body names.

This narrows the architecture boundary: SolidCraft can preserve a
semantic placement address for its own pattern omission; the same
engine does not preserve general two-axis template names as member
references. Do not equate omission with selecting a generated body
for a downstream Move or cut. The earlier failed dynamic material
and Move probes remain decisive for that separate contract.

### Internal candidate complete draft feedback and review

#1028 at `65d7774e7215d92fbe3194e511d7502c0dcc5038`,
[run 49230146886](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49230146886)
passed 1859 unit, 479 integration, 539 tooling, seven architecture
and 741 measured SolidCraft cases across four workers. The check
duration was 292.3 s (backend layer 218.9 s). The code is unchanged in
Ready head `3be9084ee86cb3727391fa857369379306d73f5d`; the latter
restores the inherited build request and adds the authoritative
architecture description and review note. The candidate is now Ready
for the normal exact-head/current-base gate. No owner merge or new
step has been requested; S161 and its archived snapshot remain intact.

### Planned reconciliation of the independent complete-set candidate

Only after the internal result-lifetime change has been integrated
and its permanent checks have passed, reconcile #1027 with the
accepted base. The code review of the two branches identifies two
overlapping sites:

1. Keep the current-result mapping and material/no-result distinction
   from #1028. Add #1027's existing complete-set operand demand to
   the same ledger. Its `operands(index)` must require a nonempty
   material tuple and exact current ownership for every member,
   not merely membership in the live keys. Keep the ordered tuple.
2. In SolidExecutor, retain both the exact complete-set producer
   binding and the existing planned no-result classification at
   the ledger commit. Do not change SolidCraft command serialization,
   topology history, or any of the previously verified scope guards.

Retain the complete-set candidate's existing source and geometry
tests. Add independent regression assertions that an older complete
tuple cannot resolve when all physical handles are retained in a
later result, that a previously removed handle being observed again
does not revive the older tuple, and that None and an empty material
tuple both refuse nonempty operand demand. The old feature binding
must remain available. Full current-base acceptance is required
after reconciliation; green runs on the two separate candidates
are not evidence for their combined tree.

No branch reconciliation or dependent implementation is performed
by this plan. No new public contract or step number is allocated.


## 23. P3c design preparation: fixed participants are not a complete-set selector

This is preparation for a subsequent review only. #1028 must complete
integration and permanent checks, then #1027 must reconcile and obtain
its own reviewed acceptance. No dependent code or public syntax is
authorized by this section.

The existing neutral `BooleanIR` has exactly one left ShapeIR receiver,
one right tool, receiver origin and a single receiver Lineage. The
existing `ExtrudeIR` describes planar construction, not material
participants. A public list of independent receiver shapes therefore
cannot be added merely by loosening a type check on BooleanIR: owner
validation, root collection, material dependencies, lineage and
serialization would need to represent every consumed receiver explicitly.

For the first actual fixed-participant caller, review a finite
one-sided cut from an independent root-plane sketch, on exactly two
distinct explicitly authored same-owner single-body results. Both
selected results are consumed as authored results, even if a physical
body survives unchanged. Other roots remain independent. Initially
exclude face-attached or through-all tools, joins, dynamic body-set
membership, individual pattern members, copied or shared operands,
component-local selection, and further operations on a result whose
cardinality may vary. The result may be empty, one body or multiple
bodies. This is an evidence-bounded first caller, not a general
material-operation API decision.

| Layer | Required design boundary |
| --- | --- |
| Frontend and neutral IR | Preserve exact ordered receiver identities and tool, owner-local exclusivity and parameter dependencies. Review concrete public syntax and neutral lineage before implementation. Do not overload a scalar Shape reference to silently mean one arbitrary member. |
| PlannedCommand | A fixed list of explicitly selected result indices is a different demand from one scalar index or a whole set from one producer. Extend the existing plan only when an actual caller requires it, not with a parallel scheduler. |
| ExtrudeCommand | Reuse the already measured `targets` wire field. Preserve existing scalar binding and exact one-element serialization; a fixed multi-target binding must require a distinct ordered nonempty sequence. |
| Result validation | For selected handles P and unrelated live/completed inventory, validate exact created, removed and changed effects and the resulting inventory. Order retained selected handles by authored selection, then new outputs by observed response order. The existing ValidatedTransition already carries result identities and consumed handles. |
| BodyExecution | Transfer all selected current handles to the single new result; retire removed ones. Empty material tuple remains distinct from no result. Independent current roots and historical feature bindings are preserved. |

The fixed scope must not be encoded by a frozen name list from a
count-driven pattern. The measured dynamic material counterexample
and two-axis template-name counterexample remain explicit refusals.
No implicit all-intersecting fallback: it would change an unrelated
overlapping root. Do not translate one authored operation into two
independent cuts simply to avoid representing its joint material
result, since split/removal, feature history and saved edits have
different semantics.

Before selecting a public contract, compare the pinned production
Forge material authoring surface and neutral ownership representation.
The prior production pattern comparison is not a material-API
comparison. Preserve source/geometry verification from #1026,
especially an unchanged intersecting sentinel, partial cut, split,
complete consumption and saved restoration. No new product change
or milestone is introduced here.


### Pinned production material contract comparison

Production SCPF main at `0baee90cba948910821673293c2c58b8c58673f5`
was reviewed read-only. Its
[Shape operators](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/shape.py)
and [BooleanShape](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/operations.py)
express exactly one target and one tool. The
[BooleanIR](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/ir/body.py)
requires typed BodyIR operands; the
[body normalizer](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/ir/normalizers/body.py)
retains the single target during attached operation normalization.
Its [ExtrudeIR](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/ir/operations.py)
requires one typed target and matching sketch support for attached
join/cut. The
[SolidCraft operations lowering](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/backends/solidcraft/operations.py)
serializes `targets: [name]` for applied extrusion.

Preserve the accepted single-receiver public behavior. Explicit
independent multi-receiver material authoring would be a CBPF
extension, not restoration of the reviewed production contract.
An upstream command accepting multiple target names does not imply
production frontend support. No change to production source, no
execution claim about SCPF, and no proposed breaking change to
existing CBPF scalar methods. This comparison supports the need
for a reviewed explicit authored participant representation rather
than an undocumented list overload.


### Final Ready evidence for the internal candidate

PR #1028 at exact Ready head
`3be9084ee86cb3727391fa857369379306d73f5d`, base
`09f857ded50aa48889cadbf342b8aca71e787ec5`,
[run 49231009197](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49231009197)
passed all configured primary layers: 1859 unit, 479 integration,
539 tooling, seven architecture and 741 measured SolidCraft cases.
Total check duration 366.2 s, measured backend layer 279.7 s.
The push-triggered earlier run at the same head was superseded by
the Ready event and cancelled. No required check or test assertion
was weakened. The candidate is eligible for owner review and merge
subject to current-head/base freshness; no integration or permanent
acceptance is claimed. S161 remains the accepted baseline.

### Existing scalar empty material path: independent measured control

Research #1026 at `76f1ee7af4247fc80f7b0d20a2ce3aaff98c898a`,
[run 49231743764](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49231743764),
passed two direct neutral adapter cases on unchanged S161. A 5 x 5 x
10 mm receiver is completely consumed by a depth-driven Box cut.
The first model has zero bodies; the second has only its intersecting
independent sentinel. Both return the exact initial created-body
inventory, save/reopen, restore the receiver at depths five and two
with analytic bounds and volumes, then return to complete consumption
at depth ten. The emitted command selects only A, and the actual
cut feature identity remains stable. The sentinel stays unchanged.

Initial research run 49231602192 reached the correct empty execution
result but stopped at an incorrect test assumption that an unnamed
primitive cut always appears in ExecutionResult.created_features.
The corrected oracle observes the actual last SolidCraft command
and timeline feature directly. Geometry, inventory and saved-edit
assertions are unchanged. This establishes existing scalar replay,
not a new public multi-participant contract, and does not change
#1028 or its acceptance inventory.


## 24. Fixed participation and authored dependency review (2026-12-14)

The maintainer's 07:11 UTC continuation resumes P3. At this checkpoint
#1028 remains open and Ready on the same base with successful formal
acceptance, but there is no owner merge request. Keep #1027 independent
until #1028 has been integrated and its permanent checks verified.
S161 remains accepted; S162 remains parked.

### Initial contact does not define the fixed participant set

Research-only #1026 at `41a9f462fb7d2e4bdc25b5b74baa2499c11a154e`,
[run 49233398264](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49233398264),
passed two direct SolidCraft cases and static checks.

The finite planar cutter covers receiver A throughout. Receiver B is
positioned by an upstream parameter-driven Move, initially either fully
inside the cutter or fully outside. Both are explicitly selected with
`targets: ["A", "B"]`. An unselected sentinel intersects the cutter
throughout. Edit B through full, partial and absent contact and edit
the cut depth, saving and reopening after each edit.

The analytic checks measure each receiver's own volume and bounds:
A retains 25*(10-depth) mm³; B retains 250-5*overlap*depth mm³;
the sentinel retains 16 mm³ and its exact bounds. Both starting
conditions pass all edits, and the cut feature identity is stable.
The initial response may only report a subset of the selected handles
as changed; the test does not require an unchanged selected handle to
appear in changed_bodies.

This supports a fixed authored selection independent of its initial
geometric overlap. It does not establish dynamic membership from a
pattern or arbitrary member selection. A subsequent result should own
all retained selected handles, not only the handles reported changed.
Unselected live and completed inventory must remain independent.

### Existing authoring and neutral dependencies

Read the exact S161 source on DEV
`09f857ded50aa48889cadbf342b8aca71e787ec5`.

| Existing implementation | Consequence for a reviewed multi-participant design |
| --- | --- |
| frontend/authoring.py: AuthoringScope, require_application, register | The owner-local root collection already supports consuming several explicit roots in one registration, with rollback through atomic_registration. require_application checks owner and configuration, not current root membership. A multi-receiver operation needs explicit distinct-current-root preflight, not merely a list passed to register. |
| frontend/operations.py: Operand, Application | The existing applied-feature path prepares an ordered scalar receiver chain. Do not represent a joint material result as sequential Application.steps or fabricate one primary receiver. |
| frontend/bodies/shape.py: Shape._apply_operand | Verifies the exact previous receiver for every step and captures one scalar lineage. Preserve the existing path and source keys for scalar operations. |
| ir/operations/history.py: Lineage, receiver_history, material_dependencies | Lineage has one receiver and tools; receiver_history and historical offsets are a linear spine. Traversal of material dependencies is a separate concern. A joint result must expose all consumed material inputs without inventing a privileged receiver or allowing implicit historical face/feature selection across the joint boundary. |
| ir/component.py: validate_owner | Validates component and occurrence chronology, not a complete shape dependency ownership graph. Neutral input needs the same exclusive material-root use rule independently of the frontend. |
| backend/solidcraft/translators/shape.py: _CopyPlan.collect, validate_pattern_tool_uses, _contains_sheet, _available | Existing graph traversal uses material_dependencies; the availability guard currently consumes scalar target/tool indices. A future fixed participant demand must participate in this same traversal and availability contract. |
| backend/solidcraft/translators/plan.py: PlannedCommand | Separate fixed receiver indices from scalar target/tool and the complete-set demand in #1027. Preserve typed command binding and the existing result role distinction. |

Review preference: keep historical single-receiver lineage separate
from general consumed material dependencies. The first joint result
should be an explicit terminal boundary for existing scalar history
selectors; it must not be made eligible for existing operations merely
because the current body count happens to be one. No public syntax or
new IR type is selected here. Compare alternatives only against an
actual authored multi-receiver caller after P3a/P3b acceptance.

Proposed source acceptance for the eventual first caller: reject duplicate
receiver identity, previously consumed receiver, cross-owner receiver,
independent reuse of a consumed receiver/tool, and a configured receiver
without changing collected roots. Verify one successful registration
consumes the selected roots and tool exactly once, leaves unrelated
roots in order, and emits one material operation. Neutral IR validation
must enforce the same dependencies even without a frontend authoring
scope. Preserve the existing scalar, copy, attachment and historical
feature paths and do not weaken their tests.

This is design preparation only. Neither #1028 nor #1027 was changed;
the research branch retains all earlier failing probes.


### Named downstream member target changes the wrong geometry

Research #1026 at `30d85fc7154aa8bb66901e3ce82e1096f613ca25`,
[run 49233801810](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49233801810),
passed static checks and the one-axis control. The two-axis case
failed the independent material selection oracle.

Author a rectangular pattern of 6 mm cubes, initially 2x2, with
`body_name_template: "Grid_{i}"`. Select the measured station (1,0)
using its observed name Grid_2. Apply a 2 mm bottom cut covering
the full possible grid, with exactly that one target. Save/reopen,
edit first pitch to 14 mm and first count to three; then change
second count to three. Every parameter change reports no errors.

| Logical station | Expected volume (mm³) | Observed volume (mm³) | Observed name |
| --- | ---: | ---: | --- |
| (1,0), selected | 144 | 216 | Grid_3 |
| (0,2), unselected | 216 | 144 | Grid_2 |

The cut now modifies the wrong body. This is stronger evidence than
the previous name-renumbering probe: it is a silent geometry error
when a downstream name-based material operand is assumed to identify
a logical member. Both bodies are closed and their horizontal bounds
and exact grid positions are correct. The one-axis control retains
the selected station through the tested count/pitch edits and reopening;
that limited success is not a general member reference.

The first run 49233671510 stopped on formatting; the exact formatter
diff was applied without changing any assertion. The failing geometry
oracle is retained on #1026.

### Requirements for a future engine-supported member selection

Pinned SolidCraft 0.61.0 source confirms ExtrudeParams.targets and
participants are StringList fields, and MoveParams.bodies is also a
StringList. Occurrence paths in MoveParams identify component copies,
not arbitrary body pattern members. In contrast, the existing
PatternAddress can store placement steps and PatternMemberKey can store
semantic source identity for omissions. It is not a general downstream
material selector in the reviewed command schemas.

An upstream capability request can therefore use the measured wrong-
station case as the minimum independent witness. An exact saved body
selection would need to bind the producer, logical placement and
semantic source member within its owner, preserve that identity when
counts or spacing change, and explicitly diagnose absence/ambiguity
instead of choosing the current occupant of the old ordinal name.
Whether an absent member should produce an inactive feature or a
diagnostic needs review; it must never modify an unrelated member.
A whole-producer selection is a separate demand: all current members,
including new members, rather than one persistent station.

Do not infer a transport format or public CBPF selector from the
omission address representation. Do not repair names in an adapter
after every parameter change: the saved model itself must rebuild
correctly. This is a proposed capability requirement, not a change
to the external repository or an assertion about later releases.


### Exact adapter response requirements for the first fixed cut

The S161 implementation of `validate_transition` uses the common
`normalize_response` and `ValidatedTransition` records. Its current
applied Extrude/Revolve/Loft check requires `identities == (target,)`.
The existing PlannedCommand.result_role likewise classifies an
ordinary applied extrusion as a single result. Preserve those scalar
contracts. A reviewed multi-receiver extrusion would require an
explicit distinct fixed-participant demand and a variable result role,
not a blanket removal of the scalar check.

For root-only fixed selection, let P be the ordered nonempty tuple
of distinct selected current handles; L the owner-local live set;
G the completed-group inventory; C, D and M the response's created,
removed and changed sets. After the existing list normalization:

- P must belong entirely to L; L and G must be disjoint.
- D and M must be subsets of P and disjoint from one another.
- C must be disjoint from the initial L and G, not just from the
  surviving names. Do not silently interpret remove/create under
  the same name as a retained handle in this bounded response contract.
- The complete returned document inventory must equal
  `((L | G) - D) | C`.
- The new ordered material result is every retained handle in P
  in authored order, followed by C in response order.
- The ledger transition consumes all of P, including unchanged
  selected handles, and commits the new result only after the
  response and required feature identity have been validated.

These rules permit no changed handles, no retained handles, and
more output handles than selected inputs. The accepted scalar
feature and dependent mirror-removal rules remain separate; no
foreign or unrelated effects are permissible for the fixed cut.
Component-local ownership checks are beyond this first scope.

Proposed negative source tests: missing/duplicate selected index,
foreign/completed participant, missing or duplicate response lists,
undeclared extra or missing inventory member, removal/change of an
unselected body, changed-and-removed overlap, created-name collision
with a live or completed body, and invalid feature identity.
The positive controls include unchanged selected members, full
consumption, split and consume, and arbitrary response order with
the specified retained-member order. After every rejected transition
the current ledger and historical feature bindings must remain
unchanged. These are reviewable future requirements, not tests
claimed to pass on a multi-participant CBPF implementation.

The independent geometry tests on #1026 remain the external oracle
for volume, bounds, saved replay and unrelated-body preservation;
a syntactically valid response is not itself proof of correct geometry.


### All selected bodies initially miss the cutter

Research #1026 at `2471484c8fb755381792038d4b5574a801af2310`,
[run 49234255962](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49234255962)
passed the independent no-initial-contact case. Two explicitly selected
5 x 5 x 10 mm bodies initially lie outside the cutter; only an unselected
sentinel intersects it. The cut is saved with both selected bodies
unchanged. An upstream shared Move then brings both selected bodies
into contact, changes their overlap and cut depth, moves them away
and back. The exact volumes, bounds, sentinel inventory and feature
identity pass through saved reopening after each edit.

The valid initial result is two unchanged selected bodies, not an
empty material result and not a no-material operation. This supports
the proposed ownership transfer of all explicitly selected bodies
regardless of changed_bodies. It does not broaden dynamic set or
member support. The earlier formatting-only failure was corrected
without changing assertions.

### Checkpoint

Three new research files cover five measured cases: four pass and
the two-dimensional named-member downstream cut fails on the wrong
station geometry. All retained older research oracles remain unchanged.
No accepted test inventory, product code, active milestone, public
API, or candidate #1028/#1027 was modified in this iteration.
The owner merge of #1028 remains the next product integration gate.


## 25. Component definition lifetime and linked occurrence pattern research (2026-12-14)

The maintainer's 07:23 UTC continuation resumes the general architecture
program. #1028 remains Ready and unmerged, #1027 remains independent,
S161 remains accepted and S162 stays parked. The independent probes
below do not authorize a dependent product change or a new step.

### Empty material result does not remove a component definition

Research #1026 at `05bb39f42e30207bf4d91ef6d1679d8e0bf1afbe`,
[run 49235027422](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49235027422),
passed both neutral-adapter cases on unchanged S161. A 5 x 5 x 10 mm
component body has an editable bottom cut. The definition has its
original occurrence and a linked occurrence translated 30 mm in X.
An intersecting root sentinel is independent of the component.

The first case starts with a partially cut body; the second starts
with complete consumption before the linked occurrence is created.
Both preserve exactly one component definition, the same two
occurrence identities, both rigid poses and the root's independent
body inventory. At depth ten the definition owns zero bodies and
only the sentinel has measured geometry. At depths five and two
the body appears in both placements, each with analytic volume
25*(10-depth) mm³ and the exact local or translated bounds.
All save/reopen and restoration checks passed.

This establishes that physical material cardinality and assembly
identity are different lifetimes, even for an initially empty
definition. A definition or occurrence cannot be retired merely
because its current material inventory is empty. This is measured
existing scalar behavior, not support for a component-local complete
set or fixed multi-participant material operation. The first
formatting-only failure was corrected without changing assertions.

### Existing assembly representation and scope for P3d

The recorded first P3d obligation is linked occurrence pattern,
followed separately by cross-owner copy and independent clone.
Existing CBPF `ComponentIR` owns its authored local objects;
`OccurrenceIR` refers to an exact preceding definition or
occurrence. `PlacementIR` owns an ordered placement action.
The current assembly planner folds poses and records linked copies;
it does not represent a count-driven occurrence result.
`AssemblyExecutor` realizes definitions first, copies next, then
placements. It records definition-owned body handles separately
from occurrence IDs, and verifies observed ownership. These are
the existing owners to extend if an actual occurrence-pattern
contract is approved. A pattern must not clone material definitions
or treat occurrence IDs as body handles in BodyExecution.

Production SCPF main at `0baee90cba948910821673293c2c58b8c58673f5`
was reviewed read-only. The existing `ModelInstance.copy` in
`cadlib/src/scpf/frontend/model_components.py` creates another
occurrence of the same reusable definition, with independent
placement and without copied attachment state. `assembly_ir.py`
separates ComponentDefinitionIR and OccurrenceIR; AssemblyIR holds
explicit definitions, occurrences and relationships. The SolidCraft
assembly lowering emits occurrence.copy for those explicit instances.
No count-driven occurrence pattern is established by those reviewed
paths; do not claim production API parity from the engine's command
family. No production source or release was changed.

Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988` provides
PatternRectangularParams.components and occurrences (exact placement
paths). Its schema explicitly distinguishes a persistent pattern
of first root-level placements from free placements created once
for other paths. Its upstream tests cover editable component counts
and survivor IDs, and a later occurrence placed once without a
timeline feature. The new independent CBPF research oracle
compares definition selection, first placement selection and later
sibling selection on the pinned runtime. Require a single shared
definition, exact source row, unaffected sibling and sentinel,
editable count/pitch/height, surviving IDs and save/reopen. Retain
any later-placement failure. This does not select a public syntax.


### Exact source placement boundary

Research #1026 at `bc6363d0273eb337037917e5a13c8ebb9a65fbb1`,
[run 49235465408](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49235465408)
passed two of three cases. Static checks also passed. The first
formatting-only run was corrected without changing the assertions.

| Direct SolidCraft source | Initial geometry | Editable saved feature |
| --- | --- | --- |
| Component definition name | Correct | Pass |
| Exact first root occurrence path | Correct | Pass |
| Exact later linked sibling path | Correct | Fail: no feature |

The two positive cases preserve the one shared definition, its single
owned body, exact original and independent sibling placements, the
root sentinel and surviving occurrence IDs. Count changes from two
to four, one and two, pitch from 15 to 18 mm and shared height from
4 to 6 mm are verified after saved reopening at each edit.

The later sibling case creates the correct initial additional
placement but returns only an occurrence ID and a warning that
the copies are placed once as free placements, with no timeline
feature, no requested name and no following source movement.
The research assertion requiring a real feature fails before
saved edits; retain it unchanged. An independent fallback control
has been prepared to measure what edits actually persist.

Proposed future first occurrence-pattern scope: exact first
root-level occurrence of one definition, one rectangular direction,
original-inclusive count and editable pitch, no nested active
placement or joint. Distinguish a pattern-produced occurrence set
from a definition and from an independent free occurrence. Verify
the feature identity, active membership and original/source
identity, rather than relying on the initial returned list of copies.
Do not silently substitute free placements for a requested saved
pattern, or claim that arbitrary occurrence paths are supported.
This is a research-supported scope proposal, not implementation
authorization. Cross-owner copy and independent clone remain later
P3d obligations.


### Free placements are linked, but not a saved pattern

Research #1026 at `525eb2b61efc93b5be8f87846a72cf12d299ef1a`,
[run 49235810637](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49235810637)
passed the independent fallback control and all selected static checks.
Three occurrences retain their exact IDs and centers (0,0,0),
(0,50,0), (15,50,0). After saved reopening, count 2 to 4, pitch
15 to 18 and count 4 to 1 do not change these placements or
membership. Height 4 to 6 changes the three measured volumes from
96 to 144 mm³ and their upper bounds. The feature remains absent
and the copies are explicitly reported as placed once.
A linked occurrence is therefore not evidence of a parametric
occurrence pattern. The failed editable-pattern oracle remains valid.


## 26. IR/backend boundary review and P3b integration gate (2026-12-14)

The maintainer explicitly asked whether the neutral IR/backend
separation remains intact before continuing P3. Review the exact
#1028 and #1027 diffs and the existing architecture rules, rather
than introducing a new abstraction or framework. #1028 remains
Ready and unmerged; #1027 remains an independent draft. No numbered
step, merge or dependent product modification is authorized.

### Responsibility review

| Layer | Owns | Must not own |
| --- | --- | --- |
| Frontend | Authored object identity, root registration, user-facing operation intent | Backend capability branching or observed handles |
| Neutral IR | Immutable authored geometry, dependency and lineage, semantic selection and component relationships | Command indices, engine feature/body IDs, response order or adapter restrictions |
| Backend core | Owner-local execution result versions, opaque handles, generic operand resolution and validated transitions | SolidCraft commands, feature names as persistent selectors or adapter capability policy |
| SolidCraft adapter | Typed command plan, exact lowering, feature binding, response validation and supported scope | Changes to authored intent or silent alternative geometry |
| Other adapters | Independent lowering or explicit unsupported diagnostic | Dependency on SolidCraft implementation |

Reviewed sources: S161 software architecture sections 2, 3 and 5,
`tests/static/test_architecture.py`, #1028 head
`3be9084ee86cb3727391fa857369379306d73f5d`, and #1027 head
`681cf29f56d69b884df968dad075bc5a81926b23`.
Both candidate diffs leave frontend and IR unchanged and introduce no
new imports across these boundaries. The existing static checks
enumerate every source module and restrict imports, independently
enforce package directions and executor dependencies, and test the
boundary policy itself. #1028's seven architecture tests passed in
its Ready run. This is evidence of import separation, not proof of
semantic correctness or geometric parity on every adapter.

In #1027, neutral BodyPatternIR still has an ordinary material
source when has_feature_source is false. Lowering may select the
producer feature on the wire to obtain its dynamic material set.
That transport choice must not turn the authored ordinary pattern
into a selected applied-feature repetition. Retain the existing
neutral serialization and lineage; verify them explicitly before
and after planning. No backend IDs may be written to the model.

### Concrete reconciliation defect and next implementation

The independent #1027 BodyExecution.operands currently checks
that all historical names are present in the live handle set. It
can incorrectly resolve an obsolete result after the same names
are retained by or recreated in a later result. This is precisely
the lifetime defect corrected for scalar operands by #1028.
Do not carry that set-subset predicate into the integrated candidate.
After #1028 is merged and its permanent evidence verified, resolve
the complete ordered nonempty material result only when every
handle is still owned by the requested result index. Reject None,
empty, missing, transferred and partially consumed results. Feature
history remains independently available. An empty material result
may be valid as a model root but is not a nonempty operand.

Keep the implementation in the existing generic ledger. The
adapter owns which operation demands a complete result and how
the producer feature is bound. Do not copy the ledger into the
adapter or add another live-handle registry.

The draft currently derives target_demand from PatternCommand and
retains a terminal_pattern result role. These are bounded adapter
implementation choices, not a general neutral taxonomy. When a
second independent set consumer is implemented, review explicit
operand demand in the typed plan separately from result kind and
observed cardinality. A pattern with count one does not become an
authored scalar receiver. Never use a backend feature ID to infer
authored selection. Do not add a public group or selector class
until a reviewed caller requires it.

The current rectangular-to-circular restrictions (outer literal
count 2, full turn, positive Z, start alignment, no suppression,
root scope) are an evidence envelope only. Do not propagate this
list into IR or frontend. Keep unsupported combinations rejected
until measured; extend by demonstrated capability families, not
consumer model exceptions. In particular do not remove the scalar
terminal guard merely because the currently observed set has one
member. Named-member selection and arbitrary occurrence paths have
separate demonstrated engine limitations; no name repair or free
placement fallback is acceptable.

### Ordered acceptance checklist after owner integration

| Check | Expected outcome |
| --- | --- |
| Whole set transferred with identical handles | Old operand rejected; new ordered operand resolves; both feature histories remain accessible |
| Whole set removed and names later recreated | Old operand rejected; new result resolves |
| Partial loss followed by recreation of the missing name | Old complete operand remains rejected |
| Empty versus no-material result, including one-member pattern | Both nonempty operand refusals; one-member set remains semantically a set for adapter eligibility |
| Failed transition, independent owner using the same display names | No partial ledger mutation or cross-owner resolution |
| Ordinary pattern lowered via a producer feature | Neutral source remains ordinary; serialization unchanged; exact producer selected in command plan |
| Unsupported set operation | Explicit translation diagnostic before geometry commands; no scalar or snapshot-name fallback |
| Public and direct IR construction of supported case | Same intent and exact geometry oracle, including count-one, count growth/shrink, pitch, orientation, sentinel and saved edits |
| Architecture and other adapters | Existing import rules unchanged; shared-core tests with opaque handles; existing Mitcad source tests, no claim of unmeasured geometric support |

First reconcile and verify the shared lifetime contract, then
replay existing measured complete-set cases and review scope
before a normal Ready gate. Do not promote the narrow prototype
as a complete P3 implementation. Further P3c/P3d product work
follows the established dependency order. S161 remains the
accepted baseline; S162 remains parked.

No product source, public contract, acceptance criteria or
accepted snapshot has been changed by this review.


## 27. Accepted result lifetime and complete-set candidate (2026-12-14)

The maintainer clarified that routine work within the approved
architecture program does not need repeated content approval.
The existing owner-authorized repository merge route remains
unchanged. Following the continuation instruction, #1028 was
merged to DEV by the Forge policy at
`7b177e6d655ae8ccb9b2839d631ab430e3983e0e`.
The accepted tree exactly matches the Ready candidate tree
`908e4bb87455ba69b2a633e6770787ba0aff1d1c`.
Permanent primary [49248759089](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49248759089)
and Extended [49249105696](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49249105696)
passed; current evidence published at dba0a787. No new milestone
or immutable archive replacement. S161 remains the accepted step.

### P3b implementation and evidence

The four stale complete-operand regressions in #1027 reproduced
the old handle-membership defect in 49246914636. Reconciled
candidate ee86a247 extends only the existing owner-index ledger,
with all four assertions retained and further empty/no-result,
atomic transfer, copy and independent feature history controls.
Focused 49249520862 passed 1901 unit, 479 source integration,
seven architecture and 11 measured cases.

Full draft 49250200128 at 8def18e8 passed 1901 unit, 479 source
integration, 539 tooling, seven architecture, 748 measured
SolidCraft cases and API evidence. The first proposed contract and
explicit verification links describe the bounded supported
ordinary set repeat, not a new public type or signature.

The literal count-two and full-circle restrictions were research
bounds, not desired general architecture. Separate direct-engine
probes passed outer count and angle independently (49250878240),
together on a two-axis set (49251257198), and with signed partial
and full turns (49251556649). Independent bounds, centers, volumes,
unrelated bodies and feature identity agree after saved edits of
both inner counts and pitches, dimensions, outer count and angle.
The research branch was synchronized to accepted DEV after the
stale-base check failed; the subsequent formatting-only issue was
corrected. No previous failed geometry oracle was removed.

The only additional product change in 8782557a was removal of
two literal-quantity predicates in the SolidCraft translator.
The former count and angle scope-refusal cases now explicitly
assert supported complete-set planning; new measured cases prove
the expanded scope. The unsupported-axis, reversal, alignment,
annotation, owner and scalar refusal paths remain. The expanded
focused run 49252053832 passed 1904 unit, 479 source integration,
seven architecture and all 13 selected measured cases, including
both neutral and public symbolic outer quantities. The supported
first composition is still root-level rectangular set followed by
circular repeat about positive Z, start alignment, no reversal or
omission, no annotations, exclusive producer/seed ownership.
No general Boolean, mirror, transform or individual member
support is claimed.

The current #1027 Ready candidate is d80f6a33; full acceptance
required. Public and neutral source remain ordinary material
pattern intent; the adapter binds the observed producer feature
only to realize its dynamic membership. Source changes are
confined to backend/core and backend/solidcraft, with no frontend
or IR changes or new dependency. Issue #1030 tracks the
independent saved-model logical member selection limitation.
P3c and P3d implementation remain subsequent obligations; retain
the existing evidence and do not claim support from this candidate.

No change to the original architecture direction, S162 parked.


### P3c preflight against the reconciled shared ledger

The exact candidate BodyExecution implementation (blob
`67250c92940796b8967d878f3988164d6e43c624`) was exercised
locally with five isolated ledger controls. Two independent scalar
results and an unrelated sentinel are recorded; a joint material
result consumes the two selected roots in authored order. The
unchanged, split-and-consumed, fully consumed and one-survivor
outcomes all preserve the sentinel and historical feature bindings,
retire both original scalar operands, and account for the final
inventory. A proposed result colliding with the sentinel is
rejected atomically; the same ledger can then commit a valid
transition. All five controls passed. These checks are local
design evidence, not committed acceptance tests or measured
multi-participant CAD behavior.

The ledger already supports this ownership transfer. Do not
introduce a second material registry for P3c. The remaining work is
an authored fixed-participant contract, ordered plan demand and
adapter effect validation as described in section 24. A fixed
selection of distinct authored results must remain separate from
a demand for all dynamically generated members of a producer;
neither is a stable individual member selector. No new public
syntax is chosen here, and no P3c product change has been made.


## 28. P3b integrated; fixed participant boundary (2026-12-14)

P3b #1027 merged via owner-authorized Forge policy at ec81f71f.
Ready 49252473195 and permanent 49253899688 plus Extended
49254240575 passed. The integrated tree equals the tested candidate.
The next P3c research candidate and required review are recorded in
[Fixed participant material operation](p3-fixed-participant-contract.md).
The upstream-history counterexamples in #1026 distinguish stable fixed
participants from complete result membership. The research-only #1031
prototype is not a new public contract or an accepted implementation.
S161 remains accepted; S162 parked.


## 29. Post-S169 preparation: oriented members versus retained results (2026-12-15)

S169 is accepted and archived. S170 #1077 remains a candidate; do not
infer accepted behavior from the implementation. Change 0439 deliberately
keeps all Split results terminal, including one-sided retention. The
neutral selector is a Keep enum; the SolidCraft adapter validates the
partition and removes one opposite observed body only in the bounded
Box/relative Move scope. No stable side accessor has been delivered.

### Independently observed feasibility

| Research evidence | Exact scope | Not established |
| --- | --- | --- |
| [#1074 / 49493538809](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49493538809), head 41c7c2a2 | Six terminal convex retention cases and two direct side-move cases. One or both sides of one Box partition move independently, with editable height, plane offset, normal reversal and saved reopening. | General side membership, public accessors, cross-owner or arbitrary downstream operations. |
| [#1075 / 49492870636](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49492870636), head a334ea3b | Consuming cut with a scaled Box receiver or scaled Box tool, partial and contained intersections, saved factor and geometry edits. | Join, intersection, disconnected or absent results, or every scaled primitive. |
| #1050 / #1032 | A fixed removal on concave stock can leave 792 rather than the expected 504 mm³ after an edit. | A producer-side selector that follows current membership. |

The first two results are measured research, not a basis for silently
lifting scalar terminal guards. The last result is a silent geometry
failure, not just a missing body name.

### Design questions for a future side-reference slice

The approved target refers to positive and negative material results,
not physical body names. A side can contain more than one body. Keep
the authored partition producer and orientation as immutable neutral
identity. A selector belongs to that producer and its owner; it cannot
be reconstructed from a generated name, ordinal or current body count.

Review two distinct extensions rather than merging their semantics:

1. Continuation of an explicitly retained result (one kept side of an
   exclusive Box). One terminal result is already the only live owner.
   A future scalar operation may be admitted in a bounded adapter
   envelope only after a measured retained-side continuation probe.
2. Independent consumption of positive and negative results of one
   complete partition. A single partition executes once, and the two
   selected results must own disjoint material. Selecting one side must
   not invalidate its sibling or leave an overlapping whole-result root.
   The existing BodyExecution ledger records one ordered result per
   operation and maps each live handle to exactly one result index.
   Its record/final contract cannot represent two independently live
   side roots simply by aliasing the same split result index. Review
   explicit logical result bindings before selecting an implementation.

The neutral IR must not encode SolidCraft's observed positive-source
and negative-created-body naming convention. That convention is
adapter-local evidence for a specific convex family. Do not introduce
a parallel body registry, and do not change the default partition
serialization, ownership or complete-set behavior.

### Proposed verification checkpoints (not implementation authorization)

| Check | Independent expectation |
| --- | --- |
| Retained positive and negative Box sides followed by relative Move | Only retained material moves; exact volume and bounds after offset, normal reversal, stock height and move edits. |
| Both sides selected and moved independently | One split feature, two distinct side bindings, no duplicate stock creation; sibling and sentinel unchanged when only one moves. |
| One side explicitly consumed by another operation | The untouched sibling remains a current root; consumed side and original stock cannot be reused independently. |
| Whole partition and one side selected together | Reject overlapping material ownership before CAD execution. |
| Foreign owner or repeated same-side selection | Reject without partial authoring or execution ledger mutation. |
| Concave side that changes from one to two pieces | Keep the complete partition behavior; refuse unsupported side-specific lowering rather than freezing initial membership. |
| Invalid plane then recovery and save/reopen | Report the invalid split; supported restored state retains orientation and exact measured material. |
| Other adapters | Neutral intent survives planning; explicit unsupported diagnostics, no cross-adapter dependency. |

For a retained-side continuation probe, use a 20 × 8 × 6 mm centered
Box and YZ at x=2. Positive volume is 384 mm³ and negative is 576 mm³;
a 15 mm Y translation preserves volume and moves the selected Y bounds
from [-4,4] to [11,19]. Reversal at 180 degrees exchanges the oriented
X half-spaces, not the physical feature identity. Include a separate
2 mm cube witness. Measure after each edit and reopening; initial
geometry alone cannot establish associative binding.

The scaled-cut feasibility can be prepared separately with no public
syntax change, but must preserve exact source consumption, scalar
eligibility, unrelated material and existing transform restrictions.
Do not start a dependent numbered product step until S170 is qualified,
merged, permanently accepted and archived. No new public contract,
step allocation or product changes are authorized by this note.


### Scaled Boolean operand research (2026-12-15)

On the accepted S169 baseline, research #1075 at a1d94eee,
[run 49502166018](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49502166018),
passed all six selected SolidCraft cases: Cut, connected Join and
nonempty Intersect, each with a scaled receiver or tool. The four
new cases used the same independent stock/tool bounds and overlap
formula as the Cut control. They check consumed tool, one closed
retained receiver, unrelated witness, exact feature identities and
saved edits. The measured result does not establish disconnected
Join, empty Intersect, split Cut, arbitrary primitive or associative
pivot combinations.

Let the independent Box X intervals be [a,b] and [c,d], overlap
L = min(b,d) - max(a,c), stock height h between 5 and 11 mm.
The common volume is 4 L (h-5); the connected Join volume is
12h(b-a) + 24(d-c) - common. Intersect bounds are
(max(a,c),-2,5) to (min(b,d),2,h). These are independent geometric
oracles, not a reconstruction from the command response. The
positive-overlap precondition is checked for each tested edit.

Source review of the S170 candidate (db21f31a; no product modification):

- Both Shape._apply_operand and Shape._apply_to currently call
  _require_scalar_result without allowing Scale. This protects both
  receiver and tool. An eventual bounded extension must distinguish
  ordinary Shape operands from feature applications; do not make
  allow_scale=True the general default.
- BooleanIR already preserves the ordered left/right dependency,
  consuming lineage and left authored origin. Its serialization
  does not need an engine handle or a special scaled-Boolean type.
- ShapeTranslator.plan_model currently rejects any non-transform
  consumer of scale_history and separately rejects Scale as an
  independent tool. These are distinct checks; changing only one
  would leave the other path unsupported. Exclusive dependency
  validation remains necessary for both branches.
- has_scale_history recognizes a contiguous transform chain, not
  arbitrary transitive Boolean ancestry. The first proposed slice
  must explicitly review post-Boolean consumers and the result
  cardinality contract. Do not silently permit references or
  arbitrary downstream features just because the immediate
  geometry becomes BooleanIR.

Proposed acceptance: exact public and neutral source equivalence for
both operand roles; atomic stale/cross-owner/source-reuse refusals;
unchanged unsupported feature applications; exact Combine and
BodyExecution effects; independent geometry through edits and save
reopen. Qualify linked definitions separately before claiming them.
Review no-contact, empty and disconnected outcomes before exposing
broader result composition. No new public signature or product
implementation is authorized here.


### Retained-side continuation research (2026-12-15)

Research #1074, exact head 5b5e57d8,
[run 49502570293](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49502570293),
passed ten selected SolidCraft cases, including both new retained-side
Move cases. After complete partition and managed removal of the opposite
side, one managed Move acts on the exact retained handle. Editable
stock displacement, height, plane offset and normal reversal, move
distance (positive and negative), invalid-plane recovery and saved
reopen agree with independent bounds and volume. The unrelated cube,
exact owner membership and distinct partition, removal and Move feature
identities survive. The earlier eight cases remain intact.

The first new run was rejected for stale PR base metadata. The
research branch was synchronized to the accepted DEV tree with its
three research files retained. That synchronization had no incremental
software change and did not execute the probes. The subsequent
invalid-plane recovery addition triggered execution; a formatting-only
failure was corrected before the successful run above. Do not count
the skipped synchronization as measured evidence.

This establishes the bounded feasibility of a retained-side continuation
independently of a product change. It does not establish the public
contract or a side-selection API for a complete partition. The present
BodyExecution tests explicitly reject partial result ownership and
duplicate final roots. PlannedCommand uses the previous command index
for both target and tool and identifies all Split commands as
terminal_split. A future complete-partition side reference therefore
requires a deliberate distinction between one producer operation and
multiple disjoint logical result identities. An explicitly retained
single side does not require that larger ledger extension. Maintain
owner-local identity and separate historical feature references.
No new product step or public contract is selected here.


### Scaled Boolean no-contact boundaries (2026-12-15)

The additional direct-engine scale-edit controls in #1075 distinguish
material connectivity from observed body identity. In [49502751617](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49502751617)
at d67a9584, the nonoverlapping Cut case passes, including recovery.
The disconnected Join fails its explicit two-body oracle: the engine
reports one closed Stock body with volume 2352 mm³ and bounds
(-10,-6,0) to (31,6,11). Those are exactly the sum of the two disjoint
volumes (1920 + 432 mm³) and the enclosing union bounds. This is not
evidence of lost material. It is also not evidence that the two pieces
are connected or independently selectable. A separate shell-count and
point-membership control is required to distinguish these questions.

In [49503010010](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49503010010)
at c7a4e91c, the preserved empty-Intersect oracle executes before the
disconnected-Join oracle. Cut again passes; Intersect explicitly reports
an empty-intersection error on the factor edit rather than publishing
the proposed empty result. The failed expectation is retained. The
positive six-case suite remains independent evidence. Do not equate
an empty material set with a successfully published empty operation,
and do not silently change a Boolean's scalar or ownership contract
to make either failure pass. These findings do not block S170.

The pinned engine's inspection schema distinguishes body records from
kernel shell counts (BodyFigures.kernel.shells). Classification of
world-space points can provide an independent material-membership
check inside each expected piece and outside the intervening gap.
Neither a handle count nor total volume alone establishes connectivity.


### Proposed retained-side Move slice (not a product change)

The measured retained-side continuation supports a narrower first
composition than independent side access. Preserve the existing
`Shape.split(plane, keep=Keep.POSITIVE).move(x=..., y=..., z=...)`
syntax and its negative counterpart. No new public selector or method
is needed. Proposed first scope is an exclusive unannotated Box and
existing relative Move history, one oriented retention and an ordered
relative Move chain. Keep.BOTH remains terminal; other downstream
operations and geometric references remain refused. Retain the
current engine-independent partition boundary.

Review of the merged S170 source (678f8e04, permanent acceptance
pending) identifies the following implementation requirements:

- Shape.move currently uses _require_scalar_result with the Scale
  exception only. A narrow retained-Move eligibility decision must
  preserve all other scalar-result refusals, including after Move.
- ShapeIR.translated rejects every SplitIR, and BodyMoveIR's literal
  composite-source validation excludes SplitIR. Introduce a neutral
  distinction between a retained-side chain and a complete partition.
  Both literal and symbolic nonzero translations must use BodyMoveIR,
  not change the partition plane or initial source placement.
- A downstream BodyMoveIR may conceal a SplitIR from immediate-type
  guards. Audit references, material/appearance, copy, Boolean,
  configuration, pattern, absolute positioning, rotation and Scale
  in both frontend and direct IR. A Move-only exception must not
  turn the whole retained history into an unrestricted scalar root.
- SolidCraft plan_transform already lowers BodyMoveIR by realizing the
  previous source and emitting one managed MoveCommand. No new command
  or second body registry is needed. ShapeTranslator.plan_model
  currently requires every SplitCommand to be a final root and rejects
  every terminal_split dependency. Change these decisions together
  for the exact bounded Move chain only; do not make all Split results
  scalar on account of observed cardinality. Keep complete source
  ownership and exact post-removal result commitment.
- The executor already checks retained identity and owner membership.
  Reuse its final one-handle result as the input to the existing
  Move execution validation. The historical Split/Remove feature
  identities are evidence, not live operands. Rotation about an
  authored origin is a distinct unresolved contract.

Proposed acceptance includes direct neutral and public source
equivalence, symbolic and literal displacement, repeated moves and
zero-offset behavior, atomic stale-source and unsupported-operation
refusals before CAD execution, preserved complete/concave Split,
and a measured independent geometry oracle with both retained sides,
orientation reversal, source/plane/move edits, invalid-plane recovery,
saved reopening, exact owner membership and unaffected sentinel.
Root cases have direct-engine evidence; qualify definition-local
cases independently before claiming them. The broader approved
parts.positive/negative target remains a separate ownership design
problem. No step number or implementation is allocated by this note.


### Independent Boolean boundary controls

Focused [49504098607](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49504098607)
at 96196ac7 passed both separate boundary controls on the merged
S170 source. The original two-body and empty-result oracles remain
unchanged in #1075. The focused run intentionally selects the new
test file only; it is not acceptance of the original broader suite.

For disconnected Join, one Stock identity contains two closed
kernel shells. Volume is the sum of the independent box volumes,
the bounds enclose both pieces, and exact point classification
reports material inside both pieces and outside the intervening
gap. Returning to an overlapping factor restores one shell.
Saved reopening preserves these results and the managed feature
identity. Intersect reports an explicit empty-intersection error
when overlap disappears, then recovers at a valid factor with
exact overlap bounds and volume and saved reopening. This does
not establish publication of an empty successful result.

Consequently body count, shell count and authored result cardinality
are distinct. A future scaled Boolean contract cannot require one
connected component just because one body handle is retained, or
promise successful empty Intersect. Review the existing Boolean
contract first rather than changing the desired test results to
fit the observed command. No product implementation is changed.
