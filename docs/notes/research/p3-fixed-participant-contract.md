# P3c — Fixed participant material operation

Design candidate, 2026-12-14. Part of #947 / #948. Do not treat this
document or research PR #1031 as an accepted public contract.

## Current decision boundary (14 December, after Forge replay)

The historical proposals and experiments below record the evolution of
the candidate. The latest verified scope supersedes earlier narrower
experimental limits, but does not expand the accepted DEV API.

| Contract element | Proposed public behavior and current measured scope |
| --- | --- |
| Entry point | `cut(*, targets: tuple[Shape, ...], tool: Shape) -> Shape`; public candidate now exported on draft #1031 only. |
| Authoring | Two or more distinct current roots, one separate tool, same owner, exclusive material ancestry; atomic replacement, no primary receiver. |
| Result | One terminal material result that may contain zero, one or several bodies. No scalar reference, annotation, configuration, transform or downstream material operation is promised. |
| Target realization | Independent Box and Z-axis Cylinder histories, including supported relative moves. No cardinality-changing upstream producer, material member selector or cross-owner joint. |
| Tool realization | Unnamed, untransformed, positive finite single-sided XY sketch extrusion starting at zero; ordinary default profile selection over Rectangle2D/Circle2D entities. Nested loops retain the ordinary extrusion material meaning. No explicit profile selection, offset, taper, through-all, sketch patterns, projections or dimensions in this first measured adapter family. |
| Owner | Root or unannotated component-local definition, including nested definitions and linked instances. Validate the entire owner partition before and after the operation, including empty definitions. |
| Saved edits | Dimensions, depth, supported moves, no initial contact, splitting, consumption, full restoration and repeated reopening, with an unaffected intersecting witness. |
| Other backends | Neutral authoring contains no engine data or names. A backend without a verified mapping must reject execution explicitly. |
| Existing behavior | Binary subtraction, receiver-specific feature references and ordinary scalar operations are unchanged; no silent automatic conversion of existing cuts. |

The initial public review needs only the operation spelling, bounded
terminal-result contract and the next numbered step decision. It does
not need to settle persistent logical members, dynamic participants,
general result transforms or cross-owner operations first. Those
remain separate research families. The public binding and its API/specification/verification records are
prepared on the draft for review. After the numbered-step decision, run
normal Ready acceptance on the exact resulting tree, then follow the
existing owner-authorized merge and permanent/archive procedure.

The latest full draft regression [49280730245](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49280730245) at `e217a0da366a24aafa201eb7dde34b0e9ac5666c` passed 2071 unit, 483 source integration, 539 tooling, seven architecture and 771 measured SolidCraft cases (166 + 252 + 166 + 187). The 3871 cases and all API checks are successful draft evidence, not Ready acceptance. Publication and archive were skipped. Neither this result nor the earlier focused evidence authorizes public export or a milestone change.


## Preconditions and measured evidence

P3a and the first P3b complete-set operation are integrated on DEV.
P3b Ready run 49252473195 passed 1904 unit, 479 source integration,
539 tooling, seven architecture and 750 measured SolidCraft cases.
Forge policy integrated #1027 at ec81f71fc94a7998fdce9af3d3a139b9982b929e.
The integrated tree matches the tested candidate; permanent primary
49253899688 and Extended 49254240575 passed. S161 remains the accepted
numbered step and S162 stays parked.

The prior direct SolidCraft witnesses establish one finite explicit
multi-target extrusion cut on independently authored bodies. The joint
result can retain unchanged selected bodies, split or consume selected
material, or become empty. The unselected intersecting sentinel must
remain unchanged. Explicit selection is independent of initial contact.

The new upstream-history probe in #1026 establishes a necessary boundary.
Initially A and B are selected scalar bodies. A prior parameter-driven
cut on A can remove or split it. A second cut explicitly selects A and B,
with an independent intersecting sentinel.

| Saved edit | Direct-engine evidence | Consequence |
| --- | --- | --- |
| Earlier cut consumes A | 49254430167: targets reports unknown body A | Fixed body-name selection cannot follow an absent authored result |
| Earlier cut splits A | 49255257831: a split member retains 100 mm³ instead of the expected 80 mm³ | Fixed names do not select all current members of the earlier result |
| Earlier cut consumes A using participants | 49255824498: same unknown body A error | Changing the selection field is not a solution |
| Earlier cut splits A using participants | 49256137883: same 100 instead of 80 mm³ | The alternate selection field also silently misses new material |

All four failing geometry assertions remain on the research branch.
Issue #1032 tracks the broader dynamic participation capability separately
from the individual member selection in #1030. Do not
reinterpret a replay error as success or reconstruct the feature after
each parameter edit. The distinction between fixed authored roots,
complete current membership and one persistent logical member is essential.

## Operand demands

| Demand | Authored meaning | Execution requirement |
| --- | --- | --- |
| Scalar | One current material body | Resolve exactly one current handle |
| Complete set | All current members of one producer | Preserve complete ordered membership and producer replay |
| Fixed scalar participants | Ordered distinct authored scalar results | Resolve each current singleton in its own owner; prove stable membership for the supported saved history |
| Logical member | One semantic member of a producer | Requires persistent selection across membership edits; #1030 |
| No material operand | Independent creation or history-only operation | No implicit material target |

A result observed to contain one body is not necessarily a scalar result.
A valid empty material result is distinct from an operation without a
material result. Neither becomes an eligible nonempty operand by using
an earlier body name. Component and occurrence identities have their
own lifetime.

The shared BodyExecution ledger owns current material result indices and
opaque observed handles; it does not own CAD capability or replay
eligibility. No second ownership registry is needed. The adapter owns
the mapping to supported operations and the validation of their effects.

## Proposed first authored operation

Recommend a single explicit joint cut, rather than a privileged primary
receiver with additional targets, a Python loop of scalar cuts, or a new
general-purpose public group hierarchy. One possible spelling for review:

```python
# Proposed syntax, not implemented.
from cbpf import Box, Sketch, Rectangle2D, cut

left = Box(5, 5, 10).move(x=-10)
right = Box(5, 5, 10).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 2)

tool = sketch.extrude(3)
model = cut(targets=(left, right), tool=tool)
```

The syntax is a review proposal only. The first neutral operation needs
an ordered tuple of exact authored receiver results and one tool. It
creates one joint material result, not a tuple of unrelated application
steps. Reuse Shape and ShapeIR as the existing carriers of result intent,
including ordinary body sets, unless review identifies a reason not to.
Do not invent a scalar lineage receiver. Keep receiver_history and its
existing scalar feature selectors separate from material dependency
traversal; a joint result is a boundary for those selectors.

Frontend preflight must check distinct exact identities, same owner,
current roots, tool ownership, and existing configuration restrictions
before changing the authoring scope. Consume all selected roots and the
tool in one existing atomic_registration/register operation. The same
exclusive dependency rule must be checked for direct neutral IR;
Python authoring scope cannot be the only validation boundary.

The first SolidCraft realization should be deliberately limited to
independent stable scalar roots and a finite principal-plane sketch
extrusion tool with explicit selected profiles. Supported initial source
families and edits require measured evidence. A dynamic pattern, a
cardinality-changing prior material history, a member selector, a
face-attached or through-all tool, component-local participation, and a
named or suppressed joint result are outside this first contract.
These are adapter support limits, not engine-specific IR fields.

## Implementation boundary

Research #1031 introduces only a candidate fixed scalar resolution
method in the existing generic ledger, an explicit fixed target binding
on the existing ExtrudeCommand, and one pure exact-effect validation
path in existing results.py. It is not connected to the public frontend,
neutral IR planner or production executor. Do not merge this unused
prototype as production support.

For the actual caller, review typed plan demand separately from result
role and observed cardinality. A minimal fixed-target index tuple on the
existing plan can be considered alongside its scalar target/tool and
complete-set demand; require exclusive modes and validate dependencies
before command execution. Do not introduce a parallel execution path or
duplicate the ledger. Lower the supported tool directly to one extrusion
cut; do not realize temporary tool bodies or silently choose the first
target. Bind observed target names only inside the SolidCraft adapter.

For selected ordered handles P, live owner-local inventory L, completed
inventory G, created C, changed M and removed D, require:

- P contains distinct current handles, P is a subset of L, and L and G
  are disjoint.
- M and D are disjoint subsets of P. A selected unchanged body still
  participates.
- C is disjoint from the initial L and G, including removed names.
- Returned document inventory equals ((L union G) minus D) union C.
- The result is retained P in authored order followed by C in observed
  response order. Consume all P in one ledger transition.
- Validate feature identity and all response lists before committing.
  Preserve unrelated roots and independent feature history.

This is an observed effect contract, not proof of actual geometric
provenance. Direct independent geometry measurements remain required.

## Acceptance plan after contract review

1. Preserve existing scalar authoring, source and history tests. Prove
   duplicate, stale, cross-owner, shared and invalid selected root
   rejection without partial registration. Prove direct neutral
   validation and unchanged backend-independent serialization.
2. Prove one explicit ordered fixed-participant plan, correct dependency
   traversal and refusal of dynamic/terminal or unsupported operands.
   No implicit scalar substitution or unselected targets.
3. Prove actual command binding, exact inventory, feature identity,
   unchanged selected members, split and consume, empty result,
   generated-name collisions, missing inventory and foreign effects.
4. Execute the supported operation through both direct IR and public
   authoring; measure analytic bounds and volumes, unrelated bodies,
   selected membership, saved edits and reopening. Include initial
   no-contact, split, full consumption and restoration controls.
5. Link functional specification, backend realization, verification and
   executable test identities. Run ordinary full Ready acceptance and
   permanent verification before any next dependent product step.

Do not expose a public operation or change the numbered step order
without review. Keep #1026 counterexamples and #1030 independent. No
claim of general multi-body Boolean, transform or occurrence support.


## Prototype evidence and neutral source audit

Candidate a272f988 on #1031 passed focused run 49256906211:
1968 unit (+64), 479 source integration, seven architecture and three
measured direct-command cases. The three cases independently prove
partial cutting, initial split and consumption, and an initially empty
selected result with an unrelated surviving body. The command binds
the ordered targets through the existing generic ledger, validates the
actual response and commits the proposed material transition. Save,
reopen and parameter edits agree with analytic geometry. This is not
yet a public or direct neutral joint-operation test.

The source review at integrated P3b ec81f71f identified additional
obligations before adding the first authored joint operation:

| Existing owner | Required change or verification |
| --- | --- |
| frontend/bodies/shape.py: _apply_operand | Do not route a joint operation through the ordered one-receiver Application chain. Use one explicit registration transaction, preserving all scalar paths. |
| frontend/authoring.py: require_application, active_owner_roots, register | Check current selected roots by object identity before one atomic registration; do not rely on require_owned alone. |
| ir/component.py: validate_owner | Existing recursion validates component and occurrence ownership/chronology, not arbitrary ShapeIR material dependency ownership. Add the joint-operation exclusive dependency rule at a neutral owner boundary, including direct IR and separate definitions. |
| ir/operations/history.py: material_dependencies, receiver_history | Expose all joint material dependencies without manufacturing a scalar lineage. Applied-feature selectors must stop at this joint result boundary. |
| ir/shape.py: origin_coordinates, translated, center_position | Unknown geometry can fall back to a position or constructor datum. A joint result must not inherit these scalar fallback semantics accidentally. Explicitly refuse unsupported single-body datum, face and transformation use; do not invent a preferred receiver. |
| frontend/bodies/shape.py: face, origin, center, rename, with_material | Existing Shape methods can construct unresolved references or annotations without physical body count knowledge. Guard the semantic joint-result boundary, including initially one surviving body. Keep independent owner-frame semantics distinct from scalar body datums. |
| backend/solidcraft/translators/plan.py and shape.py | Separate fixed ordered receiver indices from scalar target/tool and dynamic complete-set demand. Include all consumed dependencies in current availability checks. Terminal joint material results must not become scalar operands solely by observing a singleton. |
| backend/solidcraft/executors/solid.py | Reuse the same sketch realization, typed command binding, pure effect validation and BodyExecution commit; the prototype is not a second production execution route. |

The initial focused runs caught formatting, missing test-contract
docstrings, abstract-set typing and public-before-private definition
ordering. Corrected those implementation issues without changing
acceptance criteria. No public API or neutral IR changes were made.

The expanded candidate d38c6560 passed the primary focused job of
run 49257707888: 1968 unit, 479 source integration, seven architecture
and all five measured direct-command cases. The additional two cases
verify complete document consumption and restoration, and independently
parameter-moved stable scalar roots that initially have no cutter
contact. Both preserve exact authored participation after saved edits.
The prototype remains draft: no neutral joint operation, public
signature or production executor integration has been implemented.


## Neutral joint material operation prototype (2026-12-14)

The next continuation developed the same research draft #1031 into an
end-to-end neutral model and SolidCraft adapter candidate. This is a
design prototype, not approval of a public API or a new numbered step.
The neutral `JointCutIR(targets, tool)` retains an ordered tuple of
equal-status authored results and a separate tool. It supplies no
single receiver lineage, origin or body datum. Material dependency
traversal includes every operand; owner validation rejects repeated
consumption, including across independent definitions. Linked
occurrences reference a definition rather than duplicating its
authored material. No SolidCraft identity is stored in this type.

The SolidCraft plan has explicit ordered fixed-target indices, distinct
from scalar target/tool and complete-set demand. Its terminal joint
result role does not depend on observed cardinality. The first adapter
scope is stable independent Box roots (including relative moves),
a finite positive XY rectangular sketch tool, and an unannotated,
unconfigured root result. The existing executor resolves the current
handles with the shared ledger, binds one extrusion and validates
its complete effects before one ownership transition. No temporary
tool bodies or new executor route. Preserve the refusal of dynamic
pattern membership and cardinality-changing upstream histories.

Focused run 49260119958 at 0d46e9eb passed 1988 unit tests,
479 source integration, seven architecture and all ten selected
measured cases: the five earlier direct-command controls and five
new neutral-to-adapter cases. These include initial partial cut,
split/consume, empty selected result, empty entire model and initially
noncontacting independently moved roots, with saved replay and exact
volumes and bounds. Source tests verify dependency order, parameter
discovery, distinct identity, shared material rejection, terminal
scope even at a singleton pattern, exact planned command and explicit
Mitcad refusal. The neutral serialization is unchanged by planning
and execution. Public authoring remains unchanged.

The exact import audit required two new internal dependencies:
ir/component.py -> ir/operations/history.py and SolidCraft plan.py
-> SolidCraft commands/extrude.py. No direction or package-layer
rule was relaxed. Formatting, lint and an invalid one-axis rectangular
pattern test fixture were corrected; the latter now uses valid linear
patterns, including count one, and retains the intended refusal.
The later dependency/reference tests and independent mixed-primitive
research must be checked at their own revisions before any scope or
readiness claim. No automatic merge or milestone publication.

Follow-up b3e1059d passed focused run 49260806161 with 1991 unit,
479 source integration, seven architecture and all ten selected
measured cases. The additional tests verify shared material ancestry
rejection, independent linked occurrences of a definition containing
joint material intent, and preflight refusal of an external reference
to a consumed operand. Neutral ownership checks do not count linked
occurrences as independent material definitions. The SolidCraft
adapter audits exact incoming shape references alongside the material
paths; this is an adapter preflight, not a second result ledger.

Independent research #1026 at efb0084e passed run 49260720827:
one finite cut of a Box and Z-aligned Cylinder with separated circular
profiles, exact unrelated intersecting Cylinder, saved edits to both
source dimensions and depth. This gives a basis for removing the
Box-only/rectangle-only evidence limits from the same adapter lowering,
without any new neutral type or API. Test the expanded mixed-profile
candidate before claiming the broader scope.

### Public authoring review (still proposed)

Retain the proposed `cut(targets=(a, b), tool=cutter)` spelling for
review rather than making it a method of one selected body. The
existing public subtraction operator is strictly binary and the
existing Application receiver-chain validation is deliberately not
used for joint operations. The reviewed implementation should verify
the actual current root identities, not merely that the objects were
once owned by the active scope. Reject a reused or already consumed
root, configured or parameter-edited input, cross-owner input, repeated
target, and a tool also present in targets before any registration.

Reuse Shape as the result carrier. Construct the neutral intent before
mutating the authoring scope, then use one atomic registration
transaction to replace all the selected roots and the tool. A joint
result has no single body datum or applied receiver spine. The
frontend must not expose a silently resolved first-body reference;
unsupported subsequent operations must fail explicitly even if only
one body currently survives. Keep scalar subtraction, feature
selection, copy semantics and configuration behavior unchanged.
Do not place SolidCraft-specific eligibility checks in this public
function. The adapter reports unsupported realization families.

The public signature and its exact restrictions have not yet been
approved or implemented. The draft is design evidence only.


### Mixed families and owner-group evidence

Run 49261213380 at a9e77d5c passed 1991 unit, 479 source integration,
seven architecture and twelve measured cases. The new neutral-to-adapter
cases exercise Box and Z-axis Cylinder participants with circular and
mixed rectangle/circle sketch profiles. The family eligibility expansion
is confined to the SolidCraft adapter. The neutral operation, fixed
demand and ledger remain unchanged.

Run 49261670168 at 54ad87f2 passed the same source counts and thirteen
measured cases (eight neutral-to-adapter and five direct-command
controls). The additional case selects three participants in authored
order, with one unchanged, one completely consumed and one cut.
Unselected intersecting bodies in completed root/component groups
remain exact; saved edits restore material and preserve feature identity
and component membership. This tests separation of owner groups, not
component-local joint execution.

Full draft regression requested at a3bdbb3d (run 49262032983).
This does not constitute public contract approval or acceptance.
A separate component-local direct-command witness on #1026 checks
two bodies in a linked definition, complete consumption/restoration,
occurrence identity and transforms, and an intersecting root sentinel.
No component-local product eligibility has been enabled.

### Component-local candidate design

The full draft regression at a3bdbb3d passed run 49262032983:
1991 unit, 479 source integration, 539 tooling, seven architecture and
763 measured SolidCraft cases. The separate direct-command research
at 73c1fd0b passed both linked-definition cases in run 49262328799:
partial and initially empty material, exact definition and occurrence
identities, independent placement and root sentinel through saved edits.

Extend the same research prototype to component-local material ownership.
Do not add an IR type, public API, per-occurrence material operation or
second result ledger. Permit only the already measured stable participants
inside one unannotated component definition. Before the cut, observe the
complete component body inventory and verify the current local results
belong to the active definition. After validating the ordinary command
effects, compare the observed ownership partition with the expected
retained and created bodies, including the empty result case; other
definitions and previously completed bodies must retain their membership.
Commit the existing ledger transition only after both observations agree.
No additional observations are required for ordinary scalar operations.

Verify malformed ownership replies, wrong owner, lost or duplicated
members, and changed unrelated ownership in source tests. Replay the
neutral component-local operation through the adapter with linked
occurrences, initial full consumption, restoration, and splitting; verify
geometry, owner membership and feature identity. Keep public contract
review, dynamic membership, and arbitrary occurrence patterns separate.
This is experimental design evidence, not approval of a public behavior.

Component-local implementation c7aad207 passed focused run 49264051354:
2004 unit, 479 source integration, seven architecture and all seventeen
selected SolidCraft cases. The four added neutral-to-adapter cases
combine initial depth five or ten with either complete removal of both
bodies or splitting one while consuming the other. The exact linked
definition and both occurrence poses survive zero material, save/reopen
and restoration. An intersecting unselected root body remains unchanged.
The adapter uses the existing fixed-target command and ledger, with two
additional component ownership observations only for this scope. The
pure response contract rejects incorrect owner, duplicate/missing
members and changes to completed body ownership.

The next refinement retains all component definition IDs in the transient
ownership observation, even if they contain no bodies. It compares exact
membership maps before and after the operation, not just the surviving
body-name set. Additional tests retain unrelated empty definitions and
verify a nested linked definition using repeated authored body names.
This refinement is under verification. Component appearance/material
inheritance and configured or nonterminal joint results remain excluded.
The public API remains unchanged; no merge or numbered step is requested.

The stronger ownership inventory and nested duplicate-label case passed
run 49264737228 at 75653501: 2006 unit, 479 source integration, seven
architecture and eighteen selected SolidCraft cases. The nested
definition uses actual observed local body labels even when a preceding
definition has the same authored labels. Saved complete removal and
restoration leave both definitions and linked occurrence IDs/poses
intact. The transient membership map includes empty definitions and
rejects an added or missing empty definition. The root and component
paths still share one material result ledger and one effect validator.

Full draft regression requested at fe077605 (run 49265133183).
The separate later-occurrence editable pattern limitation is tracked in
#1033, with the original failing and free-placement control oracles
retained. A separate complete-occurrence-set probe on #1026 checks
two distinct definitions and a feature-based repeat through saved
count, pitch and source height edits. This is not a material body set:
the repeated results are linked placements of unchanged definitions.
No public contract change or merge is requested.

### Profile material semantics audit

Pinned SolidCraft [default_extrude_profiles](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L2075-L2135)
distinguishes omitted profile selection (drawn material, including even-odd
holes and enclosed gaps) from explicit all-region selection. The joint-cut
prototype previously forced all regions because the direct-command
witnesses used separated profiles. That is not equivalent to the neutral
tool's ordinary extrusion semantics for nested or intersecting loops.
Correct the experimental adapter to reuse the existing extrusion
selection unchanged, with the same sketch-binding path as scalar
extrusion. Keep the independent direct-command controls and all measured
geometry assertions; update the candidate wire expectation to omitted
selection and add a nested annular-cutter oracle with exact saved volumes.
No IR or public API change is needed.

### Occurrence result composition evidence

Independent research 6de25248 passed run 49265487570. A rectangular
component pattern of two distinct definitions followed by a circular
repeat of its feature maintains all current placements (two definitions,
each with twice the current grid size), exact analytic geometry and
the two original occurrence identities. Changes to both grid counts,
both pitches and the shared height survive save/reopen, including
an inner 1-by-1 grid. A root sentinel remains unchanged. This measures
complete occurrence-result replay, not persistent identification of
each individual generated occurrence.

Pinned upstream [finish_pattern and first_root_placements](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L4894-L4995)
confirm why #1033 is separate: the explicit picked-path route promotes
only eligible first root placements to a timeline feature; other
paths produce fixed linked placements. The producer-feature route
classifies occurrence composition separately from body composition.
Do not implement occurrence repetition via the material BodyExecution
ledger or substitute a definition name for an exact occurrence path.

The full component-local draft regression at fe077605 passed run
49265133183: 2006 unit, 479 source integration, 539 tooling, seven
architecture and 768 measured SolidCraft cases. The new profile
correction is a subsequent revision and needs its own verification.

Independent direct-command run 49266287854 at b91f0ae7 passed both
profile-selection controls. For concentric circles of diameter six
and two, default selection removes an annular area of 8*pi square
millimeters; explicit all-region selection removes 9*pi square
millimeters. Both selected bodies follow the saved cut-depth edits,
while the intersecting unselected body remains unchanged. This
confirms the prototype's previous forced-all selection was incorrect
for nested loops. The corrected neutral-to-adapter candidate is
a3b2c505, under focused verification in run 49266533603.

The neutral-to-adapter correction at a3b2c505 passed focused run
49266533603: 2006 unit, 479 source integration, seven architecture
and nineteen measured cases. The new annular test preserves the
inner material at three saved depths and after reopening. All earlier
root, linked-component, split/consume and nested-owner cases still pass.
The direct-command tests retain their explicit all-region selections.
A full draft regression is requested at ae7960da.

### Design review checkpoint

The proposed first public contract is one joint cut with an explicit
tuple of distinct current material roots and one separately authored
tool. All must belong to the same authoring owner; an occurrence
placement is not a material root. The operation has no preferred
receiver. The result is one authored material operation whose physical
membership may be zero, one or several bodies. A linked definition
may become empty without deleting or replacing its occurrences.

| Proposed requirement | Acceptance evidence |
| --- | --- |
| Current-root identity, distinct targets and separate tool | Reject stale, repeated, cross-owner, configured or independently edited input before changing authoring state. |
| Atomic authoring | Failure leaves the original ordered roots and all metadata intact; success consumes exactly the selected roots and tool. |
| Neutral intent | Parameter references, authored ordering and tool geometry survive inspection; no engine names, handles or occurrence IDs enter the IR. |
| Adapter realization | Bind observed stable scalar targets once; preserve ordinary sketch material semantics and validate exact inventory and owner membership before committing the material transition. |
| Saved edits | Independent geometry and owner oracles cover initial partial/empty/split results, restoration, unrelated intersecting bodies, mixed profiles and primitives, linked and nested definitions. |
| Unsupported composition | Reject dynamic participant history, individual pattern member selection, scalar datum/continuation of a joint result, unsupported configuration and inherited presentation rather than substituting a surviving body. |

The initial public signature and return restrictions are still proposed.
Do not expose an individual material member or a dynamic set selector
as part of the bounded fixed-participant contract. Do not infer
occurrence pattern support from this material operation. #1030,
#1032 and #1033 retain distinct capability blockers; the complete
occurrence-set research is separate. No numbered step, public API
or production merge has been approved by this prototype.

Nested occurrence research 8cf99766 passed both controls in run
49266789647. A parent translated by 100 mm and turned 90 degrees
contains one part with independently measured local and world frames.
The definition-name pattern follows the world X direction through
count and pitch edits, with copies remaining in the same nested owner.
Selecting the exact nested occurrence path gives the same initial
geometry and owner but creates only fixed linked placements, no
pattern feature. Their IDs and local poses remain fixed while shared
definition height edits propagate. The independent oracles confirm
the upstream source distinction and extend #1033 to nested paths.
No product occurrence-pattern contract has been introduced.


### Full regression after the profile correction (2026-12-14)

The draft primary job in [49266923819](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49266923819) at `ae7960da` completed successfully: 2006 unit, 479 source integration, 539 tooling, seven architecture and 769 measured SolidCraft cases (174 + 235 + 185 + 175). The API checks also passed. This is 3800 cases across the five stated categories, with one additional measured case compared with the pre-correction full run. Publication and archive jobs were skipped. The candidate remains a research draft, not Ready acceptance; DEV remains `ec81f71f`, S161 accepted and S162 parked.

### P3d next research: cross-owner linked placement versus independent copy

Reviewed CBPF at `ec81f71f` and SolidCraft at `4779e45a4dc7e81bded1b43a708281fc55cd3988`.

- CBPF `ir/component.py:validate_owner` requires an OccurrenceIR source to be an earlier root in the same owner. The existing assembly plan records the destination owner but `CopyOccurrenceCommand` emits only the source occurrence ID. The executor checks the returned definition ID and new occurrence ID, then records the expected parent. Do not remove the same-owner check alone: doing so would not realize the requested destination.
- SolidCraft [copy_occurrence](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component.rs#L1198-L1247) accepts an explicit destination parent and an exact source path. Default copying retains the source's local transform; `in_place: true` instead computes the destination-local transform from the selected world pose and optional world translation. A shared destination definition means that a new local child is visible under every placement of that definition. This is not a pattern feature and does not create another material definition.
- SolidCraft [PasteNewKeys](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/component.rs#L1925-L2007) and [clone implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone.rs#L297-L350) distinguish independent definition/history copies. The response exposes frozen bodies and notices for retained external links or omitted relationships. An initially identical shape is not sufficient evidence for independent editable history. The upstream generated-feature parameter independence test in component_clone_tests.rs is a useful source lead, not CBPF execution evidence.

The next direct-engine probe on #1026 will compare a linked copy into a translated, rotated parent with local versus world-preserving placement. Use a 6 x 4 x h mm source part at world (10,0,0), a destination translated (100,0,0) and turned 90 degrees about Z, and translation (0,20,0). Expect local mode to yield world center (80,10) and swapped XY extents (4,6); world mode to yield (10,20) and unchanged extents (6,4). The source retains its pose. The destination contains an unrelated child, whose exact bounds and ownership must remain unchanged. The new occurrence must reference the original definition; changing h from 4 to 6 must update both placements to volume 144 mm³ with unchanged identities through saved reopening. Check the actual destination children, source definition membership and occurrence-local transform; never infer ownership from body names.

Subsequent independent-copy probes should distinguish generated feature parameters from intentionally shared external user parameters, require new definition and feature identities, edit source and copied dimensions separately, and check saved reopening. Treat frozen geometry and omitted boundary relationships as unsupported for a fully editable independent-copy contract, not as success.

This is research within P3d, not approval of a public source-reference or placement API. Keep owner-local placement and material execution separate, and reuse the assembly planner and executor. Do not extend the material ledger to store occurrence paths. No product implementation or new numbered step is requested.


### Cross-owner linked placement measurements and architecture review

Draft research #1026, [run 49269856866](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49269856866) at `e8055436`, passed both cross-owner controls. In local mode the copied part is centered at world (80,10), with XY size (4,6); in world-preserving mode at (10,20), with XY size (6,4). The copy is a distinct occurrence of the original definition, with the destination owner verified independently through its children. The source and unrelated destination child remain unchanged. Both placements follow the height parameter 4 -> 6 -> 2 -> 4 mm, with exact bounds, volume, identity and save/reopen checks. The first run failed before execution because the new test file was not mapped in the draft test inventory; the mapping was corrected without changing the existing inventory or any assertions. These are direct-command measurements on the research branch, not CBPF public support.

The same run's independent clone probe failed before cloning: it used the wrong key for an entry in parameters.users.drives. The pinned DrivenFeature schema uses id, not feature. Corrected in `d829a370`; do not treat the initial run as a clone result. The test retains the independent geometry and dependency assertions, including the intended shared design height parameter. Upstream clone source allocates new feature parameter names and explicitly leaves document-level user parameters shared for copies in the same design (component_clone.rs:652-760).

Additional review of the integrated CBPF assembly source:

| Existing owner | Cross-owner research obligation |
| --- | --- |
| ComponentIR.__post_init__ and validate_owner | Component-local construction validates its own roots immediately. An explicit reference to an external authored definition or occurrence needs complete-model resolution; do not make an owned root appear in two owners. Preserve all local chronology, cycle and identity checks. |
| OccurrenceIR and owner_dict | Current serialization indexes only siblings. A cross-owner reference needs a stable model-local authored path or equivalent exact reference; never serialize a SolidCraft occurrence ID or infer a definition by display name. |
| backend/core/assembly.py | Current pose fold is owner-local. For a world-preserving copy, resolve the exact source and destination frames at the authored point in time and compute the destination-local pose; do not use a later moved source. |
| SolidCraft AssemblyExecutor | All definitions are realized before linked copies, then captured placements. A world-space command executed during the copy phase would see identity or otherwise incomplete placements. Review whether the existing neutral pose fold can supply an exact local pose for the subsequent existing placement phase before changing execution ordering. |
| assembly_ownership.py | Existing verification already separates definition membership from parent children, including copies. Reuse this check; validate explicit destination ownership and unchanged material inventory. |

Future shared-destination control: a destination definition has two distinct occurrences, one at (100,0) rotated +90 degrees and another at (200,0) rotated -90 degrees. A world-preserving copy into the second exact destination path must produce one new child in that shared definition, visible under both parent placements, not an additional independent definition or two unrelated children. Use analytic inverse-frame transforms and verify saved source height edits. Refuse ambiguous destination paths in a future public contract rather than guess the first occurrence. This control is planned, not executed.

No production source, frontend, IR or accepted milestone changes. S161 remains the accepted step; the cross-owner and independent clone research remains distinct from the fixed-participant P3c public contract review.


### Independent clone parameter distinction verified

[Run 49270132558](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49270132558) at `d829a370` passed all three selected SolidCraft cases and static checks. The corrected independent-copy oracle starts with a 2 mm length, width = 2 * length, and a design-level height of 4 mm. Both definitions initially measure 32 mm³. Changing only the original length to 3 mm produces 72 and 32 mm³; changing only the clone length to 4 mm produces 72 and 128 mm³. Editing the shared design height to 6 mm produces 108 and 192 mm³. The two definitions, occurrences, feature IDs, generated dimension dependencies and exact bounds survive saved reopening. No frozen body was reported. This distinguishes independent feature history from fully isolated parameter scope: the same-document user parameter remains shared by design. A future API must not describe independent clone as automatically isolating every parameter.

Next nested clone probe: one authored assembly contains two linked placements of a 2 x 3 x 4 mm child, at Y=0 and Y=20. Copy the complete assembly by X=60. Require two new definitions (parent and child), one new child body, two distinct child occurrence IDs referencing the same *new* child definition, and no frozen body. The source and cloned assembly each own one material history with two world placements. Edit generated source and cloned length separately to 3 and 5 mm; preserve the other definition's geometry, original child poses, and all occurrence identities through save/reopen. This tests preservation of an internal shared-definition graph rather than duplication per occurrence. Use a fixed bottom or center frame that is independent of the edit, and exact bounds/volumes for each placement. No public clone API or new product step authorized by this research.


### Shared destination result verified

[Run 49270358554](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49270358554) at `fa0d7589` passed four selected SolidCraft cases, including the new exact destination path control. The local pose of the one added child is (-20,-190,0). Its world centers are (10,20) under the selected second placement and (290,-20) under the first placement. Both use the same material definition as the source at (10,0). The two unrelated witness placements stay at (60,0) and (240,0). All five measured bodies, exact definition membership, occurrence IDs and saved height edits passed. This proves that a world-space copy targets a particular frame but modifies a shared owner definition; it is not a request for a private child belonging to only one occurrence.

Existing neutral Pose.compose, rotate_xyz, subtract_xyz and assembly_placement relative frame calculations already provide the basic rigid-frame math. For a fixed source world pose S and destination parent world pose P, a world-preserving copy with translation t has destination-local rotation R_P^T R_S and position R_P^T (p_S + t - p_P). The planner should preserve authored copy-time semantics and exact path provenance, and derive the local pose before the existing placement phase. Keep symbolic translation support bounded by existing saved-edit evidence; do not silently evaluate parameters to an initial numeric pose. An independently placed parent that is shared across multiple world paths is not a separate material definition per path.

The nested assembly clone test has been committed; its first run 49270589666 stopped at formatting before execution. The formatting-only correction is `cb4e2af4`, under focused verification.

A separate negative capability control is warranted for a component containing a body whose producing feature remains in another owner: upstream component_clone_tests.rs:62-77 reports frozen_bodies for this case. Create a 2 x 3 x h mm root body, transfer it into a new component, then clone that component 30 mm away. Require the reply to identify the frozen body, an independent definition/occurrence and correct initial geometry, but require that editing the source height from 4 to 6 mm updates only the original. The clone's unchanged volume and the explicit frozen-body diagnostic prove that initial geometric equivalence is not sufficient for a fully editable clone contract. Record it as a bounded engine behavior, not a supported CBPF history copy.


### Nested independent clone measured

[Run 49270694574](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49270694574) at `cb4e2af4` passed all five selected SolidCraft cases and static checks. The new nested test confirms that the two source child placements and two cloned child placements use two distinct material definitions in total, not four. The assembly copy creates exactly two new definitions (parent and child), one new body definition, and no frozen bodies. The initial four world bodies each measure 24 mm³; editing the source length to 3 mm changes only its two placements to 36 mm³ each; editing the cloned length to 5 mm changes only its two placements to 60 mm³ each. Exact owner membership, all occurrence IDs, generated feature parameter names, local poses and world bounds pass through save/reopen.

The frozen transferred-body control is now committed in the same research file. This is intentionally a different outcome from the two editable clone controls: a reported geometric snapshot must not be accepted as copied editable history. The tests are selected on the research draft only; no accepted inventory or product code has changed.

### P3d design boundary for review

A linked pattern needs an assembly occurrence result, not a material BodyPatternIR. Its seed is an exact authored occurrence or ordered occurrence group; an occurrence-result consumer selects the complete producer result, not a guessed station or the first returned ID. The original seed remains a member and continues to own the same definition relationship. Count one does not turn a managed occurrence set into a scalar placement. Keep the existing assembly planner as the neutral dependency and pose owner; the SolidCraft adapter chooses the definition/feature command path only where the measured contract matches, with explicit refusal for later or nested arbitrary selected paths (#1033). Do not use the fact that a linked copy was produced as proof of a managed feature.

For cross-owner copies, a later complete-model reference-resolution review is needed because ComponentIR currently validates a local subtree at construction and owner_dict serializes siblings by index. Preserve exact authored source paths and destination ownership instead of duplicating a definition or its material roots. An explicit world pose may select one path into a shared destination, but the new child belongs to that shared definition. For independent clones, new definitions and generated histories must be distinct while explicit design-global parameters remain shared unless a separate isolation contract is approved. Internal linked occurrences must retain their sharing relationships. Treat frozen bodies and lost or external relationships as explicit capability outcomes, never as silent success for a fully editable clone.

No public class, function signature or new execution engine is selected here. The proposed order remains managed occurrence patterns, cross-owner linked copy, independent clone; actual product delivery follows review of the P3c fixed-participant contract, with P3b member identity and dynamic participation limitations kept separate. No numbered step or merge is requested.


### Cross-owner material copy remains a separate obligation

The linked-placement evidence above does not close the cross-owner body-copy source lead in the original P3 plan. Pinned SolidCraft [solid_move_copy_tests.rs:43-116](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs#L43-L116) distinguishes an independent material result from a linked placement: solid.move with copy=true creates a new body and feature in the active destination owner, while retaining the source. It also distinguishes two world placements of one source body and captures the selected source frame for later feature editing.

Current CBPF BodyCopyIR stores one authored ShapeIR source and a nonconsuming lineage boundary. SolidCraft ShapeTranslator.validate_copy_groups explicitly rejects shared copy dependencies across component or placement boundaries. Do not remove that refusal to claim cross-owner support: it would omit exact source occurrence selection, destination frame, result ownership and replay. A future direct-engine oracle must measure source and copied bodies after dimension edits, the source pose at copy time versus later movement, exact destination ownership, and saved reopening. This is separate from occurrence.copy (no new body) and component.paste_new (new definition and copied history). No broader material-copy support is claimed here.


The frozen transferred-body control passed in [49271059058](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49271059058) at `f8df4dea`, together with the five previous P3d cases. The clone explicitly reports Outside in frozen_bodies. Both bodies initially measure 24 mm³, but source height edits 4 -> 6 -> 2 -> 4 give source volumes 24 -> 36 -> 12 -> 24 mm³ while the cloned volume remains 24 mm³. Exact bounds, distinct definition and occurrence IDs, ownership and save/reopen all pass. This is a verified limitation of editable history cloning, not a fully editable clone success.

Next cross-owner material-copy probe: unique source part at (10,0,0), rotated +90 degrees, owns a centered 6 x 4 x h mm bottom-anchored body. Destination at (100,0,0), rotated -90 degrees, owns an unrelated 2 mm cube centered locally at (0,40,0) in XY. Activate the exact destination and copy the source body by world translation (0,20,0). Expect the source and copy to have world XY extents (4,6), centers (10,0) and (10,20), and the unrelated cube at (140,0). Require distinct body and feature identities and destination ownership, without any new definition or occurrence. Source height edits must reach both bodies; a later source occurrence move should not relocate the already captured copy frame. Retain any contrary geometry result as a research finding. No new public contract or product implementation.


### Iteration checkpoint

Reviewed the unchanged P3c candidate `ae7960da` again: fixed operand resolution delegates to the existing BodyExecution.operand current-owner checks; the complete effect is returned by one ValidatedTransition and committed by the existing ledger. The component ownership observations are transient before/after validation maps, not a second result registry. The fixed-target family restrictions remain in the SolidCraft translator. Direct neutral JointCutIR carries only targets and tool. The current draft still excludes configured, annotated, dynamic-participant and nonterminal joint results, and the public operation remains unapproved. No product code or acceptance threshold was changed in this iteration.

Cross-owner material-copy probe committed at `f9615ec6`; focused run [49271545149](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49271545149) requested. Do not treat the initial source/destination frame or edit expectations as measured until this run's result is checked. The earlier six P3d direct-command controls passed at `f8df4dea`.


### Cross-owner material copy measured and next exact-source control (2026-12-14)

[Run 49271545149](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49271545149) at `f9615ec6` completed all seven focused SolidCraft cases, static checks, verification, build and pages successfully. The new material-copy control preserves the captured world frame of the body while creating an independent body and feature in the destination component, without creating any definition or occurrence. Source height edits reach both original and copy, the unrelated witness remains unchanged, and moving the source occurrence from X=10 to X=15 leaves the copied body at (10,20). Saved reopening and subsequent height edits pass.

The next probe separates an exact source occurrence from a shared definition. Use two placements of one 6 x 4 x h mm part, at (10,0) rotated +90 degrees and at (50,0) unrotated, plus a root witness. Copy both placed bodies in one material operation, translated +20 world Y, into the root. Resolve each placed name from the actual measurement and independently corroborate the source path, definition and bounds using occurrence.properties; never build a placed-body name by concatenation. Expect two new root bodies, one new material feature, no new definitions or occurrences, the initial four part bodies at (10,0), (50,0), (10,20), (50,20), and unchanged witness. Change h from 4 to 6 mm and move only the second source occurrence +10 world X; both copied frames must stay fixed, all four bodies must continue following h, and save/reopen must preserve these distinctions. This remains a direct-command research case, not an accepted CBPF source-selection rule.


### Source path and feature cardinality review

The new two-placement material-copy probe was committed in #1026 at `e3bdf676`; focused run [49275724231](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49275724231) is in progress. The previous run stopped at formatting, corrected without changing geometric assertions.

The pinned source exposes an important additional distinction: `solid.move` with `occurrences` and copy=true calls independent component Paste New, not material copy from an exact occurrence path. For material copy it accepts placed body names. `inspect.measure(names_only=true)` reports world name and definition name but not occurrence path; `occurrence.properties` reports the definition body name and exact path. The current research oracle uses distinct analytic positions to correlate observations, not a proposed production selection algorithm. Do not select by bounds in production: coincident placements can share identical geometry and bounds. An exact identity mapping between a placed body and its path must be established before a general cross-owner material reference can be implemented.

Also, SolidCraft [frames::split_move](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/frames.rs#L1386-L1441) can split one command over different frames. [move_split](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L4199-L4235) reports a first feature plus a features list. A neutral authored operation is not necessarily one backend feature. For any grouped material operation, validate the full observed feature membership and its relationship to the output bodies; do not identify the complete effect by the first ID alone. The pending geometry probe does not yet assert the exact feature multiplicity; verify the reply and add a separate exact cardinality assertion based on the engine path before calling the result a complete feature-identity proof.


### Public authoring review: reuse the existing registration transaction

At integrated DEV `ec81f71f`, the exported API contains no module-level cut function, so the proposed spelling has no current top-level name conflict. This is not authorization to introduce it. The implementation review must preserve the existing public binary subtraction and authoring behavior:

- `require_application` checks ownership, configuration and parameter edits, but does not check current root membership. `register` removes operands with a tolerant pop and retains their owner records. Therefore the proposed joint authoring entry point must check exact current root identity and distinct operands before registration; an object recorded in owners may already have been consumed. The existing `require_body_copy_source` demonstrates the required identity check within an active owner.
- `atomic_registration` restores roots, owners and definition caches in place. `Shape.__init__` captures and registers immediately; avoid constructing a publicly registered intermediate result before all validation is complete. Reuse the existing prepared-result registration approach in `Shape._apply_operand`, without routing a joint result into its scalar receiver-chain loop.
- `prepare_capture` validates without mutating the active Feature. It must reject a joint operation in a named feature context until naming and suppression semantics are deliberately specified. Verify the feature capture state, ordered roots and all metadata after rejection.
- Outside a collected authoring scope, existing shapes and binary operators can be defined without registration. The proposed public contract must explicitly address that case rather than silently requiring a context because active_owner_roots raises when there is none. For a first bounded contract, preserve pure construction where possible and validate final neutral ownership in ModelIR; active authoring scopes still require current-root membership. This is a review proposal, not an accepted behavior.
- The terminal joint result may be empty or singleton at one evaluation. It still cannot acquire scalar datum, named feature, configuration or subsequent Boolean behavior by inspecting its current body count. Verify all entry points that expose these semantics, including public Shape properties and direct IR. Reuse existing diagnostics where the meaning matches; do not make SolidCraft-specific families part of the frontend.

The two-placed-source geometry test passed with all eight selected cases in run 49275724231. The strengthened feature-membership oracle at `bf10d56b` additionally requires the two frame-split feature IDs, stable timeline names and a one-to-one history relation to the two copied material bodies, rather than considering the response's first feature sufficient. Its result is pending. No new public contract or product implementation.


### Full split-frame material result verified

Focused run [49276072733](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49276072733) at `bf10d56b` passed all eight selected SolidCraft cases, static checks and independent verification/build/pages jobs. The two differently rotated placements of one definition produce two distinct root body results and two distinct feature IDs from one solid.move command. Each copied body's observed history includes exactly one of those two features; both IDs and ownership survive parameter changes, source movement and reopening. The source definition and original two occurrences stay intact. The neutral operation/result contract must therefore allow one authored operation to be realized by several engine features when their semantics are verified; the first feature alone is not the whole result.

Further source review found an exact path-to-world-name capability in the pinned SolidCraft selection interface, separate from the geometry correlation used in the earlier oracle: select.set accepts occurrence paths; selection.get resolves an occurrence to its placed body names and a selected world body to its component, occurrence_path and optional source_body. See [selection.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/selection.rs) and [select.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/select.rs). These commands mutate transient selection state, so this is not yet a production resolution approach. Prefer a read-only exact placed-body query for an adapter contract.

Research control: instantiate the same parent assembly twice at an identical pose, with one child definition and a single local child occurrence ID. Select each exact parent/child path and read its world body name; verify the reverse mapping by selecting each returned body and checking the full path, component ID and definition name. Require distinct names despite identical geometry and identical last occurrence ID. Move only the second parent by +30 world X, verify the path/body correlation again, and copy the second exact child body into the root +20 world Y. Verify geometry, source definition/occurrence inventory, copied feature and saved parameter edits. Preserve a preexisting root witness selection across the diagnostic queries in the test. Do not derive a name from position, label concatenation or ordering. This is a feasibility probe, not approval of selection-based adapter execution.


### Coincident nested source path verified

Focused run [49276589027](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49276589027) at `c79090f0` passed all nine selected SolidCraft cases, including exact nested body resolution. Two coincident placements of one parent assembly share the same child definition and local child occurrence ID. The complete root-to-child paths resolve to distinct world body names, and the reverse selection query reports the exact full path and source definition body for each. The oracle requires both mappings, not merely two names. After moving only the second parent by 30 mm, the copied second child is centered at (30,20), not (0,20). The original bodies, root witness, definition/occurrence inventory, copied feature and saved height edits all pass. The diagnostic query restores its initial witness selection.

This removes the uncertainty about whether the pinned engine internally distinguishes coincident paths; it does not establish a general read-only adapter API. The observed selection commands are used only in the research fixture. A production solution must explicitly account for selection-state effects, command costs and headless/Desktop consistency, or prefer a read-only query exposing the same path/name mapping. No geometry matching, string synthesis or temporary placement changes may be used for identity resolution. The new path evidence does not solve saved logical pattern-member identity (#1030) or editable occurrence pattern seed selection (#1033).

### Consolidated decision status

The central composition matrix now distinguishes the two merged internal changes, the full-regression P3c draft and all measured P3d capability families. The next product boundary is the bounded P3c authoring contract, already described above. Keep the public decision, normative specification and normal full Ready acceptance separate from direct-engine research. Cross-owner material copies, linked occurrence patterns and clones are design preparations and do not authorize a dependent public implementation. No active step, accepted test inventory, runtime pin or production source changed.


### Next P3c work batch: test the authoring boundary before public export

The continuation request follows the concrete proposed cut(targets=(a, b), tool=cutter) syntax. Prepare the existing #1031 draft for a public-contract decision; do not infer approval of a new numbered step or publish the API. Add a private frontend authoring candidate in the existing Shape module, not a second result class or execution path. Its behavior and tests should be reusable when the entry point is approved.

1. Reuse current scope identity, require_application and atomic_registration. Require two or more distinct Shape objects, separate tool, exact current roots when a collection is active, and no configured or independently edited input even outside a scope. Pure construction without an active collector remains possible.
2. Build the existing JointCutIR before mutation. Reuse neutral owner validation for shared material ancestry, including any independently retained Shape roots in the active scope. Validate active named-feature capture without changing it. Preserve other roots and metadata on failure; register the final intent exactly once.
3. Prove successful ordered identity and root replacement, equal-valued distinct targets, pure construction, repeated/tool/stale/cross-owner/configured/edited rejection, shared ancestry and named-feature rejection. Run the existing unit and architecture tests and keep all measured geometry criteria.
4. Review the terminal result boundary separately. The first public contract must prevent treating a joint result as an ordinary scalar shape or changing its configuration, annotation or geometry while retaining existing scalar behavior. Do not invent a separate public set hierarchy; if necessary, report the remaining entry points before public export.

Keep ci.yml at S161, S162 parked, and #1031 a research draft. No public import, API declaration, accepted behavior or merge is requested by this experiment. Update the issue and final review with exact test outcomes and any remaining design decisions.


### Draft authoring candidate and compatibility review

The #1031 candidate now includes a private authoring entry point with the proposed keyword-only targets/tool arguments, not an exported public function. It uses existing scope records and an atomic registration, one neutral JointCutIR and the existing owner validation. The newly added import edge is frontend/bodies/shape.py -> ir/component.py, not a dependency on a backend. The existing shape carrier remains unchanged in type; terminal joint results refuse scalar methods, annotations and configuration before registration. Direct neutral Face and Reference construction also refuses a joint result with no unique body datum. Neither rejection depends on initial result count.

Production Forge comparison remains pinned at `0baee90cba948910821673293c2c58b8c58673f5`: [Shape.__sub__](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/shape.py#L92-L98), [BooleanShape](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/frontend/operations.py#L15-L24) and [BooleanIR](https://github.com/brainboxemb/lib.py.cad.scpf/blob/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf/ir/body.py#L64-L81) use one target and one tool. Preserve the existing binary subtraction operator and its receiver history in both design and tests. The joint operation would be a CBPF extension, not a claim of production Forge parity or an incompatible reinterpretation of subtraction.

If the public entry point is approved, retain the existing `booleans.cut` binary API record. A separate function-form record (proposed ID `booleans.joint_cut`) can use public name cut and the existing function binding mechanism. Do not edit the binary record to pretend that its two operands have become a tuple. No API YAML or export has changed in this draft.

Compiler verification must respect existing explicit model selection versus implicit collected roots: when an independent witness is required in the model, use implicit collection and assign the joint result to a variable other than model. An explicit model result intentionally selects that one root; it is not a request to change the compiler's ordinary selection semantics. The next source checks should cover memory and file compilation, both implicit root and component ownership, parameters discovered through all selected operands, and a fresh load after a rejected stale-root operation. Preserve the existing distinction between source/IR verification and measured backend integration.

Full draft verification requested at `84f9cf77`, run [49278305999](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49278305999). This revision includes the new authoring and terminal-rejection tests. Do not report passing counts until the exact run is checked; the earlier 3,800 tests apply to the previous neutral/adapter candidate, not these frontend additions.


### Ownership validation consistency review

The current fixed-target executor requests before/after component inventory only when native_owner is non-null. At the design root, the response validator checks the complete body-name inventory but does not independently check the partition by definition. The existing assembly verification is conditional on linked occurrences; a root joint cut between separately completed component groups can therefore pass the pure inventory check while a faulty response has moved a body between owners. The measured three-participant control already observes owner membership; the missing obligation is the adapter's own exact validation, not a demonstrated SolidCraft geometry failure.

Unify the candidate joint-cut effect check for root owner 0 and positive definition IDs. Reuse the same transient component.list before/after observations and existing pure ownership comparison. Require the exact full inventory and unchanged foreign owners for every fixed-target joint cut, including an empty root result. No extra queries for ordinary scalar commands, no new ledger or engine-specific field in the IR. Source tests should reject foreign or root reparenting, lost/added empty definitions, and missing observations; the existing root and nested geometry oracles must remain unchanged.


### Full draft regression of the private authoring candidate

Full run [49278305999](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49278305999) at `84f9cf77` passed 2063 unit (+57 authoring cases), 479 source integration, 539 tooling, seven architecture and 769 measured SolidCraft cases (174 + 235 + 185 + 175). Total 3857 across the stated five categories. Active API and source API checks, verification, build and pages also passed. No public import or API record was introduced; accepted S161 remains unchanged.

Subsequent candidate changes unify the root and component ownership observations, preserving the existing effect validator and ledger. Root owner zero is now explicitly checked, with negative tests for reparented retained/created/foreign bodies, duplicate membership, added/lost empty definitions and missing observations. The same candidate also refuses an OccurrenceDatum on a joint-result shape (a component or occurrence frame remains usable independently of material membership), and adds source compiler checks for implicit and explicit root selection, linked definition, file/memory equivalence, parameter discovery and a fresh load after stale-root rejection. Focused run [49279567771](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49279567771) requested at `e62c0daf`. Do not equate the preceding full regression with verification of these later changes.


Focused run 49279567771 passed 2071 unit, 483 source integration, seven architecture and all fourteen neutral-to-adapter geometry cases after the root owner change. It then failed the first earlier direct-command contract fixture: the fixture called validate_transition itself without the newly mandatory ownership observations. This was a real fixture integration omission, not a geometry failure. Update both direct fixtures to observe actual component.list before/after, rather than weakening the contract; correction `ccaad854`. Retain all original geometry and identity assertions.

Next end-to-end candidate check belongs to integration/forge, not the backend integration directory. Use the private candidate in a compiled model with two 5 x 5 x h mm boxes at X=-10 and +10, a 30 x 7 mm XY cutter and an independent 2 mm root witness. Compare implicit root and linked-component cases (second occurrence translated +60 X). For cut depth d<h, each selected body has bounds Z=[d,h] and volume 25(h-d) mm³; for d>=h both disappear and the component definition and linked occurrence IDs remain. Verify depth and height edits across zero/restored material, exact feature ID and owner membership, unchanged witness, saved reopening, unchanged neutral serialization, exactly one bound cut and no temporary material tool. This is experimental authoring-to-Forge evidence, not a public API example or acceptance gate.

Focused run [49279892717](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49279892717) at `ccaad854` passed 2071 unit, 483 source integration, seven architecture and all nineteen selected SolidCraft cases, including both repaired direct fixture families. Verification, build and pages checks also passed. The added owner observations are real query responses, not fabricated inventory. No measured oracle was relaxed.

The end-to-end authoring probe is now implemented in the existing Forge integration layer, with root and linked-component cases and a common independent geometry oracle. It checks full material consumption/restoration, parameter edits, source order, ownership, occurrence IDs and poses, saved reopen, exact command binding and preserved neutral serialization. Draft inventory and focused request now include the two cases. Run [49280464146](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49280464146) at `381030b5` is requested; the result must be observed before claiming success.

Focused run [49280464146](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49280464146) at `381030b5` passed 2071 unit, 483 source integration, seven architecture and all 21 selected measured cases, including both new Forge authoring cases. All independent verification/build/pages jobs passed. The root and linked-component cases consume and restore the entire selected material through both depth and target-height changes, preserve an intersecting unselected witness, and retain the original feature and occurrence identities across repeated saved reopen. The compiler's neutral model remains unchanged; exactly one solid.extrude command binds B/A in authored order and no solid.combine fallback is present. This closes the private candidate's end-to-end witness, not public API approval.

Full draft regression requested at `e217a0da`, [49280730245](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49280730245), with all primary layers and the expanded draft inventory. Its result remains separate from the observed focused success. S161 remains the accepted numbered step; S162 is parked.


### Public-contract preparation and coverage review after full draft feedback

The exact #1031 head `e217a0da366a24aafa201eb7dde34b0e9ac5666c`
has completed [49280730245](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49280730245).
The primary runner reports 337.5 seconds, of which the SolidCraft phase
accounts for 250.4 seconds. All selected jobs passed, including build,
verification and pages; publication and archival jobs were skipped. The
five stated test categories total 3871 cases. This is measured feedback
on the private candidate, not an accepted numbered step.

Keep the decision limited to a single public function and its terminal
result contract. For example, a designer can shorten two separate
bottom-anchored 5 × 5 × 10 mm blocks with one finite extrusion:

```python
# Proposed public API; not available from the current DEV package.
from cbpf import Anchor, Box, Parameter, Rectangle2D, Sketch, cut

height = Parameter("height_mm", 10)
depth = Parameter("depth_mm", 2)
a = Box(5, 5, height, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, height, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(depth))
```

For positive valid depth d and height h, the two selected blocks each
retain 25(h-d) mm³ if d < h; neither retains material when d >= h.
Increasing h or reducing d can restore the bodies in the saved SolidCraft
model. The result is not a single body when one happens to survive. No
claim is made for zero or negative edited cutting depth. When other
independent shapes are also required, use the existing implicit collection
route instead of assigning just the joint result to the explicit model root.
These example semantics are already exercised using the private entry point.

#### Proposed traceability ownership (review only)

Extend the existing shape-composition family rather than create a separate
specification system or reinterpret `booleans.cut`. The identifiers below
are proposals and are not yet declared in the executable contract files.

| Proposed requirement or verification | Current evidence / intended owner |
| --- | --- |
| SPEC-SHAPE-JOINT-CUT: exact ordered selection, distinct tool and exclusive same-owner material consumption | API `booleans.joint_cut` (function binding); `tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_replaces_exact_roots_once`; `test_equal_geometry_keeps_distinct_authored_targets` |
| VER-SHAPE-JOINT-CUT-REJECTION: reject invalid roots atomically, preserve metadata and terminal result behavior | Separate criteria using the existing invalid-selection, stale-root, cross-owner, metadata, shared-ancestry, capture and rollback tests; `test_joint_result_is_not_a_scalar_operand` |
| VER-SHAPE-JOINT-CUT-IR: neutral ordered dependencies, no privileged receiver or scalar datum | `tests/unit/backend/test_joint_cut_plan.py::test_joint_cut_has_no_privileged_receiver`; direct invalid-dependency and independent-reuse tests |
| BKS-SC-SHAPE-JOINT-CUT: one finite extrusion cut with explicit fixed participants and exact owner partition | `test_joint_cut_plan_preserves_exact_order_and_terminal_result`; component-local planning and `tests/unit/backend/test_fixed_participant_contract.py` |
| VER-SC-SHAPE-JOINT-CUT-SCOPE: refuse unsupported target histories, tool families and downstream scalar use during translation | `test_joint_cut_scope_rejects_unproven_histories`; the planned separate tool refusal matrix below; `test_other_adapter_refuses_neutral_joint_cut` covers the separate MitCAD refusal |
| VER-SC-SHAPE-JOINT-CUT-REPLAY: measured fixed participation, splitting, consumption, restored material and exact owner identity | `tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py` and direct fixed-participant controls; retain separate method/criteria for distinct scenarios |
| VER-SHAPE-JOINT-CUT-AUTHORING: compilation and saved geometry through the public operation | Existing source compiler cases in `tests/integration/source/test_authoring.py` and `tests/integration/forge/test_joint_cut_authoring_probe.py::test_joint_cut_authoring_replay`; switch to the approved public binding only after approval |

Canonical destinations after review:
`api/modeling/booleans/joint_cut.yml`,
`docs/dhf/specifications/features/shape-composition.yml`,
`docs/dhf/specifications/backends/solidcraft/shape-composition.yml` and
`docs/dhf/verification/features/shape-composition.yml`. Use existing
marker and binding conventions. Do not assign a single narrow VER to
every case in a mixed matrix. The private tests do not acquire a public
TEST identity merely by being listed here.

#### Next internal feedback: explicit tool-family refusal controls

The source review found that the existing neutral planning matrix checks
unsupported target histories and scalar continuation, but does not directly
pin the separate tool restrictions in `plan_joint_cut`. Add a cheap
unit-level matrix of otherwise valid neutral operations with a primitive
tool, shifted or named tool, negative/symmetric/interval extrusion,
taper, explicit profile selection, non-XY sketch and sketch offset.
Require a translation refusal before geometry execution and unchanged
neutral serialization. This only tests the existing private support
boundary; it does not change it or add any public API. The actual
measured replay cases and all existing assertions remain unchanged.
Use the draft static/unit request for this feedback; the full run at
e217a0da remains evidence for that revision only. A later Ready run
must execute the complete resulting tree after the public decision.

S161 remains accepted; S162 remains parked. No export, numbered step,
normative contract, product architecture change or merge is requested.


### Public candidate preparation and independent P3d count-one evidence

After the explicit bounded API example and continuation request, prepare
the proposed public binding on #1031 for review, not integration. The
first source-only run [49286851006](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49286851006)
at `61cf2331` passed 2084 unit (+13 unsupported cutter-family cases),
483 source integration and seven architecture tests. All selected jobs
passed. The new cases assert a backend translation refusal with unchanged
neutral serialization for primitive, shifted/named/annotated, negative,
symmetric, interval, tapered, explicitly selected or non-default sketch
tools. No SolidCraft execution was requested for these unit cases.

The draft public export and executable specification links are now
prepared using the existing API, Shape Composition and test owners. The
first public source gate correctly rejected the unlisted direct root
facade import; `ab9c23df` added only the actual frontend owner to the
exact dependency allowlist. The next run passed the 2084 unit tests and
architecture, then failed the explicit API concept inventory because
the new root export was not mapped. `a1cb0b9d` corrects the concept and
retains the original internal module export inventory. The exact
canonical example receives its own independent measured case, not an
inferred backend support label. Keep the new public API candidate on
the draft; do not change ci.yml or publish a milestone.

Independent P3d research [49288641485](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49288641485)
at `b38e28046550dafb5610f66640db5b28d0f4b10d` passed both complete
occurrence-set controls. In addition to the earlier initial 2 x 2
rectangular repeat, an initial 1 x 1 repeat of two distinct definitions
produces zero additional placements but an actual managed producer
feature. A circular repeat of that producer creates two linked
placements; subsequent edits grow, shrink and restore the complete
producer membership with exact geometry, definitions and seed IDs
through reopening. This is stronger than shrinking an already-created
feature to one station. It supports the existing architectural rule:
observed cardinality one per seed does not turn an occurrence set into
a scalar placement.

Next independent probe: make the outer circular count and sweep editable
as well. Include initial outer count one and positive/negative 180-degree
partial turns, using analytic center rotation and rectangular bounds
for every station. Require a managed feature even when it initially
adds no placements. Preserve the existing two initial-inner cases and
their exact inventory/geometry/saved-edit expectations. No free-copy
fallback, no product P3d implementation.


### P3d — editable outer producer and exact occurrence effects

Focused research run [49289263434](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49289263434)
at `6dccad6e505d2e0bf11fee315dd69590cf8886fd` passed all three
complete occurrence-set cases: initial inner/outer counts 1/2, 2/2,
and 2/1 (inner count applies to both rectangular directions). The
outer circular count grows and shrinks, including count one, and its
sweep changes through +180, -180 and 360 degrees. Analytic rotated
bounding boxes, closed volumes, exact shared definitions, original
seed IDs, feature identity, and saved reopen all pass. This measures
engine capability, not a public CBPF occurrence-pattern operation.

The existing neutral assembly plan and AssemblyExecutor already own
definition, placement, copy and joint relationships. A managed
occurrence result is not a material BodyPatternIR result. In pinned
SolidCraft 0.61.0, `crates/engine/src/cmd/features.rs:4776-4946`
constructs managed occurrence patterns for eligible components and
first root occurrence paths, and obtains their generated occurrence
IDs from the pattern feature. A subsequent pattern can reference that
producer feature. The returned list is not a source-occurrence
mapping for each generated placement. In particular, several current
placements can belong to the same component definition. Do not invent
a scalar source ID from a name, list position or matching geometry.
Keep the existing explicit linked-copy source contract unchanged.
Review producer-level provenance and exact current membership before
adding a neutral assembly result carrier or changing OccurrenceResult.

The next independent probe strengthens the initial execution oracle:
observe component.list before and after each pattern, require exactly
the returned new occurrence IDs, no duplicates, no changes to retained
placements, no new definitions or material bodies, exact root children
and independently predicted additions per definition. Count one must
still yield a managed feature, with an empty addition set. Retain all
existing geometric and saved-edit assertions. This is a measurement on
the research branch only, not a new product execution path.


### Public candidate source gate and current exact-tree requests

Source run [49288959812](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49288959812)
at `6a6dee6a` passed 2084 unit, 483 source integration, seven
architecture tests, API preflight/contract, source examples, and all
selected module checks. The draft has one new API ID, one SPEC,
one BKS, ten VER and 35 distinct TEST identities across existing
test owners. The canonical example has its own measured assertion.
The full draft request [49289319877](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49289319877)
at `42489a1d` restores all primary layers. The exact occurrence
response probe [49289966220](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49289966220)
at `f8747a40` is separate and retains all three earlier cases.
These requests are not acceptance evidence until their conclusions
are observed. No merge, milestone assignment or publication is made.


### Numbered architecture milestones — maintainer approval 2026-12-14 12:53 UTC

S161 stays immutable. S162 closes the already-integrated P3a/P3b
source together, not a reconstruction of two historical checkpoints.
Change 0431 and Ready PR #1035 record the approved sequence; the
previous Change 0430 / #1024 candidate remains parked without a reserved
number. S163 is the approved bounded P3c product candidate #1031,
activated only after S162 permanent acceptance and exact archive.
S164 is planned for a reviewed P3d product scope, not implementation
authorization for every occurrence family. The older step dispositions
above are historical, superseded by this checkpoint.

Public P3c full draft run
[49289319877](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49289319877)
at `42489a1dd1ac14925f92ae0cb23020efcdf2f52d` passed 2084 unit,
483 source integration, 539 tooling, seven architecture and 772
measured SolidCraft cases (3885 across these five categories), including
the exact documented example and measured API evidence. Total 326.1 s.
All affected module checks passed. This is measured feedback on the
existing S161-marked candidate; not S163 Ready acceptance.
The future S163 change record must retain the exact approved scope,
comparison to pinned SCPF, current SPEC/BKS/VER/TEST bindings, the
documented example, exact-tree acceptance, current DEV compatibility
and existing archive procedure. Do not copy research or stale step
markers into accepted source. No further dependent product edits until
S162 has been archived.

P3d exact occurrence effect research
[49289966220](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49289966220)
at `f8747a403489c3abfbc65bc1455e876bead34d02` passed all three
complete-set cases (42.2 s). At each initial pattern operation the
independently observed new IDs exactly match the response, the retained
placements and component-owned bodies remain unchanged, and the per-
definition additions equal the independent expected cardinality.
The initial inner and outer count-one cases still have a real feature
with no additional placements for that stage. This strengthens the
adapter-effect oracle without inferring an individual logical source
from list order.

A separate P3d direct-engine probe at `b892a496` now tests a rotated
first occurrence with parameter-driven X translation and a fixed
independent sibling. Both supported source routes (definition and
exact first root path) must retain a real producer and follow source
pose, pitch, count and height edits across saved reopening. The
new probe is not part of product acceptance. Its conclusion must
be checked before making a capability claim.


### S163 design preparation (not an active product step)

The approved public behavior is the equal-status material operation,
not a new result class or arbitrary body-group Boolean API. Prepare
Change 0432 after the S162 exact archive, using the existing #1031
source and the measured candidate evidence above. Record the approved
date, current S162 baseline, exact P3c scope and compatibility.

Acceptance work order:
1. Reconcile #1031 against accepted S162 without losing the step records,
   old API/verification contracts, prior geometry assertions or changes
   outside this scope. No historical snapshot mutation. Set step0163
   only after S162 permanent evidence and snapshot are verified.
2. Keep the public `cut` binding and example, separate existing
   subtraction and joint-cut contracts, neutral dependencies, exact
   current-root consumption, and adapter-specific fixed-participant
   eligibility. Explicitly document that target material/appearance and
   feature metadata, tool metadata, offset/origin/rotation, sketch
   dimensions, patterns, projections and nondefault profile selection
   are outside the measured first support envelope. The known valid
   example removes a 2 mm layer from each 5 x 5 x 10 mm block;
   each remaining body is independently measured as 200 mm³.
3. Review exact traceability, including explicit refusal by MitCAD
   (existing `test_other_adapter_refuses_neutral_joint_cut`), external
   references to consumed operands, and linked occurrences not
   duplicating authored material dependencies. These controls are
   already passing; their separate criteria and TEST identities can
   be attached during S163 rather than broadening its implementation.
4. Preserve and compare existing source, API, backend and saved-edit
   evidence. Review the pinned SCPF comparison documented in the
   architecture study; this CBPF neutral joint operation is not claimed
   as production parity. No production changes or consumer migration.
5. Update CHANGELOG, design log, current plan and formal change record;
   run source checks first if reconciliation changes executable inputs,
   then full exact-head/current-base Ready acceptance and existing owner
   integration/permanent/archive. Do not start a dependent S164
   implementation while that acceptance sequence is open.

### P3d editable source pose evidence

[49291775647](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49291775647)
at `b892a4962b67222d800972a79b886d9b5ff9758f` passed five selected
measured cases (46.5 s total; measured phase 6.59 s). The three previous
complete occurrence-set cases remain green. Both the component-name and
exact first-root-occurrence path routes retain managed pattern features
when the original occurrence has a 90-degree rotation and editable X
translation. Source X changes from 20 to 35 to -10 to 20 mm, count
grows/shrinks through one, pitch and definition height change; analytic
bounds, volumes, transform columns, exact definition inventory, original
and independent sibling IDs, and saved reopen agree after each edit.
The independent sibling stays fixed. No free-placement fallback.
The exact later-sibling limitation remains #1033.

For S164 design, distinguish the first supported authored root placement
from general occurrence paths. The actual first product lowering should
bind an observed occurrence ID/path at the adapter, not its display name;
retain the existing neutral definition and placement ownership. The
first scope may use a single root source and managed rectangular pattern
before extending to multiple producer inputs or composed occurrence sets.
No public method or result representation is approved by this experiment.


### Maintainer wishlist and scope placement (2026-12-14 13:07 UTC)

The requested additional general capabilities are Split, Scale and CNC
router-bit corner reliefs (dogbone/T-bone). They are not a request for
generic freeform splines or a change to the active S162–S164 order.

| Proposed research slot | Requirement and independent evidence |
| --- | --- |
| P3e — Split and result selection | A plane can partition one closed body with conserved total volume, exact resulting bounds, independent unaffected bodies, parameter edits and reopening. Separate a complete terminal set from logical individual selection. Preserve #1030/#1032 failures; no index or generated-name selector as a persistent public contract. |
| P3f — Scale and complete-set transforms | Uniform and per-axis positive scale with symbolic factors, explicit origin and reference-based origin considered separately. Verify analytic bounds and determinant-scaled volume, ownership, unrelated bodies and saved replay. Direct fixed body-list support does not establish dynamic complete-set selection or component scaling. |
| P5 — Machining corner reliefs | Track #1034; preserve the actual router-bit intent, selected concave corners, normal/minimal/T-bone geometry, depth, symbolic diameter and replay. No consumer-only coordinate fallback. |

Pinned SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988` provides
`solid.split_body` (plane, tool face or sketch curve chain), and
`solid.scale` (body names, scalar factor or three factors, fixed origin
or centre/reference). The plane split unit recipe includes symbolic
origin coordinates. None of this establishes CBPF public support.

The pinned
[dogbone schema](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/dogbone.rs)
and
[command](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/dogbone.rs)
show an existing solid feature, not just a sketch construction. It
accepts one body's concave edges and/or planar faces, diameter, normal,
minimal or t_bone style, optional maximum angle and tool axis. Minimal
gap stops short of the corner (not generic fit clearance); T-bone side
is longer/shorter. The report includes relieved and skipped corners.
The upstream unit tests independently derive normal relief volume
`(pi/2 - 1) * radius**2 * depth` per square corner and T-bone volume
`pi * radius**2 * depth / 2`. Blind-pocket floor preservation and
through-opening cases already exist upstream. Review the existing
edge/face selection and feature path before designing a new public
sketch API. Distinguish CAM toolpaths, sketch profiles and solid reliefs.
No claims about NRK R1 tangent blends or DXF curve export without
independent measurement. Keep #1034 as the owning feature request.

The wishlist is recorded in #947; it neither assigns new step numbers
nor changes the approved S163/S164 implementation scope.


### S164 design boundary after the measured occurrence-source cases

The first occurrence product operation needs an earlier, exact
root-level placement as its source, not a component-body operand.
The existing ComponentIR definition implicitly owns a first placement;
OccurrenceIR is an explicit linked copy; PlacementIR is an ordered rigid
pose action. Keep those existing semantics unchanged. An occurrence
pattern is a parametric assembly operation retaining its source and
adding linked placements. Its generated member count is not a Python
list size or a body result. At count one the managed feature still exists.

Proposed first spelling for review, consistent with the existing body
pattern naming but not an approved API:

```python
with Component("Part") as part:
    Box(6, 4, height)
part.at(x=offset, y=5)
part.linear_pattern(count=count, spacing=pitch, direction=Axis.X)
```

The existing Component context and placement semantics remain in charge.
Review the return/registration policy before adding the method: a
pattern-producing intent must not masquerade as one Component or
Occurrence when its observed cardinality is one. A terminal operation
handle may later become an explicit producer-set operand, but do not
introduce a collection framework or pretend that indexed generated
placements are authored stable references.

| Existing owner | Required design boundary |
| --- | --- |
| Frontend component authoring | Preserve exact earlier authored placement identity and owner order; register one pattern intent, not N copied definitions or independently placed occurrences. |
| Neutral owner validation/serialization | Retain source index, symbolic count/pitch and direction; distinguish a placement producer from definition/rigid pose. No SolidCraft IDs, names or command strings. |
| Shared assembly planning | Extend the existing AssemblyPlan as needed, retaining exact source and chronology. First scope must refuse later authored moves or joints that the existing deferred scheduling cannot preserve. |
| SolidCraft AssemblyExecutor | After realizing the selected original placement, bind its exact observed root path to one managed feature. Validate exact generated additions, unchanged retained transforms and definition inventory, including count one. |
| Assembly ownership/evidence | Extend the existing checks for explicit additions by a producer. Existing OccurrenceResult.source is a single explicit copy source; do not infer per-member ancestry from list order. A separate producer-level result field may be needed after contract review. |
| Other adapters | Refuse unsupported assembly intent without changing neutral source. |

The first geometric acceptance case is a rotated root placement with
editable X, a fixed linked sibling and an independent sentinel, then
count growth, shrink to one, pitch, source pose and shared height edits
with reopen. The earlier exact effect and complete-set cases remain
separate future composition evidence. First do not promise arbitrary
later siblings, nested paths, joints, arbitrary two-axis/circular
composition, or instance-specific material edits. #1033 preserves the
direct later-sibling failure. No free-copy fallback.

This is design preparation only. Review after S163 archive, then
allocate the agreed S164 implementation and exact public contract.


### Initial P3e/P3f measured feasibility

Independent draft #1036 on integrated S162 source:
[49294443103](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49294443103)
at `986705413aac6021d3105bbc43e657caf2de615b` passed three selected
SolidCraft cases, seven architecture tests and static/API checks.
Measured phase 5.71 s; primary run 47.2 s. Initial test-inventory and
formatting failures were fixed only on the research branch; no
geometric assertion was relaxed.

- Plane split of 20 x 8 x h stock with an independent 2 mm cube:
  x = 7, 13, 2, 18 and 7 mm, h = 6 and 9 mm. Exact bounds and
  independent volumes 8*h*x and 8*h*(20-x), conserved total,
  closed bodies, exact initial effects, unchanged witness and feature
  identity passed through saved edits and reopen.
- Fixed two-body scaling about (1, 2, 0), uniform positive scalar
  and independent positive axis factors: analytic affine bounds and
  determinant-scaled volumes, exact changed-body inventory, no
  created/removed bodies, shared source height edits and unaffected
  witness passed with save/reopen.

These prove direct engine behavior for stable participants, not a
public CBPF Split or Scale contract. They do not prove a split member
selector, behavior when a plane misses or touches the solid, or
scaling the dynamically changing result of an upstream producer.
Next compare the missing-plane transition and restoration separately
rather than hide any failure inside the valid in-range split case.


### Split missing-plane boundary

Research #1036 [49295448364](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49295448364)
at `1a88283fccabe349cc737cefdb51cc3c7521ef5d`: the original three
positive cases still passed. The new missing-plane expectation failed
at x = -2 mm; the engine explicitly reports that the entire Stock lies
on one side of Partition and there is nothing to split off. The
x = 22 case was not reached because the focused run stopped on this
failure. The failing oracle is retained. The successful plane-split
scope requires an intersection; do not claim a valid singleton
split result or automatic restore outside that range. Separate
recovery and initially missed plane behavior require further research.
This is not a failure of S162 or S163 product acceptance.

### Numbered milestone checkpoint

S162 #1035 merged at `43966f1ffb4712064ae368359dcaafc52b9f5fa7`
after Ready 49292045898; permanent primary 49293564272 passed and
published `4c485befe2f27f3e44e6f9f97fa6c0e1b3169991`. Exact
snapshot/step0162 `024337266d0959adf2b191302dfd76fc8247b95e`
has the same tree `d506fe15c5cf2bb734c6825b8ff54f106d4d7bc5`.
Markdown-only review #1037 merged at `25bd21ff`. S163 #1031
is now activated at `9a47f93a` with Change 0432, inherited build
request, full active step0163 layers and reconciled DEV ancestry.
The three previously unlinked passing unit controls receive explicit
criteria and TEST identities; no production logic or existing
assertion changed in the activation commit. Exact S163 Ready evidence
is still required. S164 remains design/research only.

### Exact occurrence inventory and split recovery (2026-12-14)

P3d [49296874380](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49296874380) at
`930631bed87ca2d10ae1002cf64f94ea76559054` passed seven focused measured
cases (7.68 s backend, 41.1 s total) on the reconciled S162 base.
The three complete-set cases and all four editable-pose cases
(initial count one/two, definition/first-root route) passed. The initial
managed feature exists even at count one; exact generated occurrence IDs
match the observed additions, and the original plus independent sibling
remain unchanged in identity. Saved edits and reopening preserve the
measured pose, bounds, volume and exact definition inventory. This is
research evidence for a terminal placement producer, not an accepted API.

Split recovery [49297114126](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49297114126)
at `add8980328d43a5540fc5e60cde6a84964d3d51b` passed both focused cases
(4.30 s backend, 59.7 s total). After a valid split, editing the plane to
x = -2 or 22 reports the expected invalid intersection. Restoring x = 12
recovers the same saved split feature, both closed results and exact
bounds/volumes through reopening. The original failing singleton oracle
remains in its separate probe; recovery is not evidence that the invalid
intermediate state is a successful split. The initially missed plane and
touching-plane cases remain unmeasured. The stale-base rejection and the
classifier-only synchronization run are not counted as geometric evidence.

### S163 Ready checkpoint

Exact-head/current-base Ready [49296490847](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49296490847) passed on `05ce79b892129c40281a16acf645037145de0729` against DEV `25bd21ff2f050168e3eb384bbd6af17e344802b8`. All 2084 unit, 483 source integration, 539 tooling, seven architecture and 772 measured SolidCraft cases passed (266.6 s); API and historical contracts passed. Owner integration requested through #1031. Permanent and archive evidence must follow before S164 product changes.

### S164 implementation inspection (design only)

Review of the actual integrated S163 assembly code confirms that
`plan_assembly` folds authored placements, then AssemblyExecutor creates
all definitions, realizes explicit linked copies, captures placements and
finally realizes joints. An initial terminal root pattern can run after
its source placement without changing that ordering, provided the first
scope refuses incompatible later source actions and joint dependencies
before any model edits. Register one assembly operation alongside the
source, not a replacement component definition; count one must still
produce a managed feature. Do not silently drop it during explicit model
root collection or component serialization.

`verify_assembly_ownership` currently checks exact occurrence membership
per definition and exact child membership for non-root owners; the root
child check is a subset. For a managed pattern, measure the root
before/after inventory and compare its delta exactly, including retained
source and unrelated siblings. Extend the existing verifier to account
for generated occurrences without inventing explicit copy ancestry or
inserting unauthored members in the authored-instance lookup. Include
malformed/duplicate/foreign IDs and incorrect transforms in inexpensive
adapter controls before measured replay. This is a proposed bounded
extension to the current assembly planner/executor, not new production
code or approval for a public collection type.

S163 #1031 integrated at `3e434af854b29e33844d47468c124160f933efc9`;
its DEV tree equals the Ready candidate tree
`7c0dfe951853c46f97277501ca5fc10233e3ca54`. Permanent execution
[49297727975](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49297727975) was
requested by the owner merge route. No S164 product changes before
permanent acceptance and exact archive.

### CNC relief measured first feasibility

Independent draft #1038 on the integrated S163 tree, not product
implementation: [49298387085](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49298387085)
at `c204eadd2bb8c80c5ea7caee14d9742b4d00069b` passed four measured
SolidCraft cases (4.77 s backend, 49.0 s primary), 2084 unit, seven
architecture and API/static checks. The first format-only failure
49298161732 was corrected without changing any geometry oracle.
For a 40 x 30 x 10 plate with a 20 x 14 blind pocket depth 6, all four
styles/selections passed: normal on four selected edges, normal on the
floor, minimal on the floor with gap 0.2, and T-bone on the floor with
longer-wall selection. The independent analytic volume, closed bounds,
unchanged separate witness, exactly four relieved corners and initial
changed-body inventory agree. Symbolic diameter edits 3→4.5→3 and
pocket width edits 20→24→20 retain the same saved feature and restore
the expected measured geometry through reopening. No public CBPF API,
through-slot/open-groove case, independently measured floor section,
shorter-wall orientation, mirrored owner case or NRK R1 blend parity
is claimed. #1034 remains the owning feature request; maintain the
numbered architecture order.


## S164 — proposed bounded product contract for maintainer review

S163 is accepted, permanent primary 49297727975 passed, exact
snapshot/step0163 is 2a335c7b8c2c7e0d6be45de9cece4884898912e9,
and completion review #1039 is integrated at 61c5a54d. This section
is a concrete design proposal, not activation of ci.yml or approval
to implement a new public contract.

### Authoring

```python
from cbpf import Axis, Box, Component, Parameter

count = Parameter("count", 3, unit="")
pitch = Parameter("pitch", 15, unit="mm")

with Component("Part") as part:
    Box(6, 4, 4)

part.at(x=20, y=5, rotation=(0, 0, 90))
part.linear_pattern(count=count, spacing=pitch, direction=Axis.X)
model = part
```

Parameter(name, value, *, unit=...) is verified against the current
public parameter record. The new pattern method itself is only proposed.

Proposed signature:
`Component.linear_pattern(*, count: Scalar, spacing: Scalar,
direction: Axis = Axis.X) -> None`. The pattern is an ordered
owner-local action referring to the original physical occurrence,
not a new component, a new copy, or a Shape. Count includes the
source; count one retains an editable feature. Direction is in
the parent coordinate system, independent of the source's local
rotation. Only positive principal directions X/Y/Z are proposed
for the initial implementation, pending measured directional
controls. Count is a positive integer or integer-valued expression;
spacing is a positive length or length expression. Do not silently
round nonintegral values. Reuse existing scalar count validation
and unit roles where applicable, not an occurrence-specific evaluator.

The initial source is a root Component definition's own first
placement (a leaf component). Later explicit linked Occurrence
sources, nested source paths, multiple patterns on the same source,
later source moves/copies, joints, relative placement dependencies,
configuration, exploded views and generated-member selection
are not in this scope. The unrelated explicitly placed sibling
in the existing measured witness is retained and unchanged.
Use a single terminal pattern action initially; do not require a
new public result collection class. Its Python return is None,
so `model = part.linear_pattern(...)` is invalid, while `model = part`
selects the original and its associated action. This proposed return
is distinct from Shape.linear_pattern, which replaces one material
root and returns a Shape. It must be documented prominently.

### Existing source and architecture impact

- AuthoringScope: register one non-consuming action only after
  validating exact active source and prefix. Rejected actions leave
  the scope unchanged. Do not register generated members. Final model
  validation catches incompatible later actions as well.
- Neutral IR: immutable OccurrencePatternIR with exact ComponentIR
  source reference, count field with unit_role "", spacing field
  with unit_role "mm", principal axis, and owner-local serialization
  using source index. Never store SolidCraft occurrence IDs, generated
  names or a transport command. Root-only eligibility is an initial
  supported product boundary; arbitrary occurrence semantics must
  not be represented as material dependencies.
- Compilation: compiler.py implicit roots currently has a fixed
  accepted-type tuple; explicit model=Component collects only
  PlacementIR actions; ordered_occurrence_roots handles explicit
  assembly selection. Extend these existing paths so a selected
  source carries its pattern action, while an unselected source and
  pattern are omitted together. No silent loss of a selected action.
  Keep model=Occurrence invalid as today. Root-only scope avoids
  silently enabling nested component collection.
- Planning: extend AssemblyPlan with the authored pattern action
  and exact source reference. The existing sequence creates definitions,
  then copies, then placement actions, then joints. A single terminal
  root pattern runs after the authored placements. Preflight incompatible
  later source actions and joints before any execution.
- SolidCraft: use the exact observed first root occurrence path
  with solid.pattern.rectangular and one direction. Require a managed
  feature even for count one; validate the reported added occurrence
  IDs, exact root and definition membership and retained transforms
  using before/after component.list. For an initial count n, verify
  exactly n-1 additions in the same definition and parent. Reject
  unexpected effects or free placement warnings. Never choose a
  component by display name to replace an occurrence selection.
- Result reporting: add one producer-level occurrence-pattern result
  to existing Design evidence (feature, source placement, definition,
  generated occurrence IDs); do not change OccurrenceResult.source
  semantics for explicit copies. Generated IDs are execution evidence,
  not persistent public member selectors. Existing verify_assembly_ownership
  should consume those observed additions; do not introduce a second
  instance registry. Existing root membership subset check needs an
  exact delta for the operation, not a global redesign.
- Other adapters: reject unsupported assembly action at planning,
  preserving the neutral model and current diagnostics.
- Pinned production SCPF 0baee90cba948910821673293c2c58b8c58673f5:
  frontend/model_components.py ModelInstance.copy produces an explicit
  linked placement; frontend/model_assembly.py Assembly and assembly_ir.py
  retain ordered authored occurrences and semantic IDs. No parametric
  occurrence-pattern method was found in those component/assembly
  contracts. Preserve explicit copy and placement behavior; proposed
  action is an extension, not parity, and production source is untouched.

### Acceptance matrix before Ready

| Layer | Required independent evidence |
| --- | --- |
| Frontend | Correct non-consuming registration; invalid count, pitch, direction, missing/stale/cross-owner source, named assembly source, repeated pattern and incompatible later actions refused; no root loss. |
| Source/IR | Memory/file equality, implicit roots, explicit model=part and selected assembly roots; parameter units, exact owner index, no backend identifiers; unselected source and its action excluded as a pair; invalid explicit return rejected. |
| Plan | Exact earlier source, ordered post-placement action, unsupported later source/copy/joint and nested-path checks before commands; MitCAD refusal. |
| Adapter | Exact wire binding and no display-name substitution, count-one feature, exact additions and no removals, duplicate/foreign IDs and malformed responses rejected; unchanged unrelated retained transforms and definition inventory. |
| Geometry | Rotated 6 x 4 x h leaf with editable origin, count growth/shrink through one, pitch and source height edits, saved reopen, exact parent-frame stations, volume and closed bounds; independent sibling/witness; initial count one and two. |
| Regression | Existing explicit copies, relative placement, joints, drawings, exploded views, body patterns and material ownership remain unchanged. |

First evidence is 49296874380 (#1026), seven passed direct-engine
cases. No claim of public CBPF support or approval yet. Review the
public method and return semantics before starting the numbered
implementation. Keep #1033 later-sibling counterexample and future
complete-set composition separate. No workaround or new framework.


### S164 evidence and design refinement

Research #1040 on accepted S163:
[49301384463](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49301384463)
passed all twelve signed principal-axis cases (52.0 s total, 10.29 s
measured phase). [49302546780](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49302546780)
at `99fa1fc1a3e72f29f57b222aa7fbc3107ce55422` passed twenty cases
(47.0 s total, 10.90 s measured phase), extending those controls to
both signs of two nonprincipal unit vectors (3/5, 4/5, 0) and
(1/3, -2/3, 2/3). Each initial count one/two retains a managed
feature. Exact initial additions, unchanged retained occurrence
records, independent definition and witness, rotated geometry,
parent-frame translations and parameter edits with reopen agree.
A positive-axis-only restriction is unnecessary for these measured
cases. Use existing Axis | Vector semantics if approved.

Pinned SolidCraft [features.rs:4789–4997](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L4789-L4997)
explains the later-placement counterexample. finish_pattern accepts an
exact picked placement as a managed Pattern only for a new pattern
in the root or identity active frame, when first_root_placements
resolves every path to the component's first root-level occurrence
and no definition occurs twice. It stores component IDs for managed
reconciliation. Otherwise it adds free placements once and returns
a warning, not a feature. Substituting a component display name for
a later occurrence changes the selected physical source. This is
a real engine capability boundary, not a CBPF translation mistake.
Use the exact observed root path at the adapter and require a feature;
never take the free-placement route as successful parametric intent.
Keep #1033 open.

The earlier proposed None-returning method is the minimal
action-only alternative. On review of explicit model selection and
future complete-set composition, the recommended contract for review
is a small terminal producer handle instead:

```python
with Component("Part") as part:
    Box(6, 4, 4)
part.at(x=20, y=5, rotation=(0, 0, 90))
row = part.linear_pattern(count=count, spacing=pitch, direction=Axis.X)
model = row
```

This does not require a public collection framework. One
OccurrencePattern authoring handle identifies the authored
producer, not an individual generated occurrence or Python list.
It retains the original placement as a dependency; it has no
indexing, iteration, individual selection, copy, move, joints or
subsequent geometry initially. Implicit root collection includes
the source and action. Explicit model=row selects the source,
its prior placement and its pattern; explicit model=part selects
the original only, in accordance with explicit model selection.
Using an assembly sum to select a result handle is deferred;
implicit root collection retains unrelated witnesses. This avoids
silently treating a pattern result as the source Component and
keeps future complete-set operations possible without changing the
meaning of existing Component methods.

Refinement of the neutral contract: OccurrencePatternIR can carry
an exact ComponentIR or OccurrenceIR source and owner-local source
index. It represents the authored operation, regardless of which
adapter can execute it. The SolidCraft translation preflight owns
the first-root eligibility, not the neutral data structure.
The first public supported scope may be a root Component's own
placement; do not make a neutral class that permanently encodes
SolidCraft's present limitation. Keep backend IDs and paths in the
adapter. Preserve the existing authored-instance lookup and one
producer-level observed result. No public type or signature has
yet been approved or implemented.

### CNC relief extension

#1038 [49301887660](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49301887660)
at `dfb992106a2ff76e7e3e526c3093393d73da23ad` passed six measured
cases (8.74 s geometry, 61.4 s total), 2084 unit and seven architecture
tests. In addition to the earlier four blind-pocket style/selection
cases, the through slot and open-ended blind groove passed with
symbolic cut length and diameter, exact changed-body inventory,
expected four/two relieved corners, volume and closed bounds,
unchanged separate witness and saved reopening. Through-slot top
selection correctly reported the four convex outside corners as
skipped. A separate destructive intersection of the reopened blind
pocket or groove with its entire 40 x 30 x 4 floor slab independently
retained all 4800 mm³. This is evidence against unintended removal
below the floor for those cases. It does not establish a public API,
mirrored owner behavior, R1 tangent blends or T-bone side orientation
parity with the consumer geometry.


### Dynamic scale boundary

The pinned SolidCraft scale handler in
[features.rs:8775 onward](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features.rs#L8775-L8818)
requires a nonempty explicit body-name list; it stores that list
in the Scale feature. The feature has no producer-set selector.
The origin or associative centre/reference describes the pivot,
not dynamic participant membership.

Research #1036 [49303159764](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49303159764)
at `0a8a60aa5d4e79983ec711d74aa4d107b0e9e423` confirms the boundary.
Two initially selected 6 x 4 x 2 mm patterned bodies scale correctly
by two about the fixed origin, to closed 384 mm³ bodies. On saved
count 2→4, only the original two scale; the two new bodies retain
48 mm³ and their unscaled positions, without an edit error.
Count 4→1 reports unknown body Seed (2) in Resize. Count 1→3
again scales only the two originally named bodies. Count 3→2
restores the original expected geometry. Unrelated material is
unchanged and valid intermediate states reopen with the same
geometry. The intended complete-set assertion deliberately fails
and is preserved; do not lower arbitrary complete-set Scale to a
frozen list of initial names. Stable fixed-participant uniform
and anisotropic Scale evidence remains valid.

The preceding focused runs 49302451022 and 49302708976 were
respectively a format-only failure and an erroneous independent
volume expectation (192 instead of 6*4*2*2^3 = 384 mm³). Both were
corrected before interpreting the actual engine failure; neither
is evidence of a backend defect. No geometric tolerance relaxed.
This is the same general dynamic-participation problem as #1032
but a distinct transform operation. No public Scale implementation
or numbered-step change is authorized by this probe.

### Follow-up evidence (2026-12-14)

- Root occurrence pattern: PR #1040, run 49303386759, 22 measured cases passed (signed principal/nonprincipal directions, initial counts 1/2, and whole named root subassembly preserving shared child identities/local placements). Public contract proposal: `s164-occurrence-pattern-contract.md`; no product API implemented.
- Associative scale pivot: PR #1036, run 49304619706, both bounding-box centre and vertex reference cases passed, including dimension/factor edits and reopen. This verifies fixed participants, not dynamic pattern-set membership. The earlier dynamic-membership counterexample remains open and is not bypassed.
- CNC: PR #1038, run 49301887660, six measured cases passed; through-slot and open-ended groove included. Separate reopened-floor intersection retained 4800 mm³. T-bone side-specific surface-station test is additional, not covered by this run.


### CNC side-selection evidence (2026-12-14)

[49307451101](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49307451101)
on #1038 at `264bdfaf24c8cab2c9d746d5a0e8150ad537f3a1`
passed nine measured cases (7.92 s in the backend test phase) and
2084 unit tests. Both longer and shorter T-bone wall selections are
verified on 20 x 14 and 10 x 14 mm blind pockets. The independent
surface-station rays distinguish the removed material next to each
of the two walls at all four corners, after bit-diameter and
pocket-width edits and reopening. The complementary geometry
confirms the selection is not a fixed X/Y axis choice within this
scope. All earlier relief styles, open/through openings, material
volumes and floor checks remain in the focused run. Equal wall
lengths, edits that reverse the length ordering, rotated component
ownership and R1 tangent blends remain separate unverified cases.
No public CBPF machining API has been approved or implemented.


### Parametric T-bone wall-order reversal (2026-12-14)

[49313571195](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49313571195)
at `633f9bb451e238792d437d6f824f7d9c7e0a6b11` passed all 13 measured
cases (17.38 s geometry). Four new cases reverse the relative wall
lengths while retaining the same relief feature: 20→12→20 mm and
10→18→10 mm with the other wall fixed at 14 mm, for both longer and
shorter selections. Independent surface-station rays verify that
the relief transfers to the newly selected wall at all four corners.
Exact volume, closed stock, the separate witness and the full pocket
floor remain correct. Each intermediate model is saved and reopened.
All nine earlier cases remain covered. This proves dynamic wall-length
selection within the measured rectangular blind-pocket scope; equal
lengths, transformed component ownership and tangent blends are still
separate. No public API has been approved or implemented.


### Linked-definition T-bone wall selection (2026-12-14)

[49327292998](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49327292998)
at `501932e222cdc539ed58e3e6526172bfc7357733` on #1038 passed
all fifteen measured CNC cases (20.2 s backend phase) and 2084
unit tests. The earlier thirteen root cases include both wall-order
crossing directions (20→12 and 10→18 mm width for a 14 mm pocket).
Two new cases create the relief feature inside an unplaced component
definition, then link and place it at +90° and -90° about Z.

For both longer and shorter selection, twenty independent world-space
rays (ten per occurrence) verify the pocket floor and relief stations
on each wall, not just total volume. Geometry, the shared definition,
the two independently captured rigid poses and the root witness
remain correct during 20→12→20 mm pocket-width edits, 3→4.5→2→3 mm
bit-diameter edits and reopening. These are geometry-before-placement
tests consistent with the existing assembly executor. Equal wall
length and tangent-blend semantics remain unverified. No public CNC
API or production implementation is approved.

### S164 Ready candidate and remaining gate (2026-12-14)

The owner approved the bounded root occurrence-pattern contract; product implementation is #1041 at `a1b4ea1f31e387f56f96746d48d9629069c5d18a`. Full Ready run [49324194181](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49324194181) succeeded (2118 unit, 487 integration, 539 tooling, 7 architecture, 796 SolidCraft measured cases). The candidate is not yet merged or archived. The next numbered product milestone requires the owner-authorized merge followed by permanent acceptance and exact archive. Independent Split/Scale/CNC engine research remains separate. Current proposals: `p3-split-implementation-proposal.md` and `p3-scale-implementation-proposal.md`.

### Square-pocket T-bone tie behavior (2026-12-14)

[49329717677](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49329717677) at `9628b71f365951a5b638186ad269bb797ab22f10` passed all 19 measured geometry cases (27.5 s backend phase), 2084 unit and 7 architecture tests. The four new cases start with equal wall lengths and change 14→18→14 mm, or start with unequal lengths and change 20→14→20 mm, for both longer/shorter styles. Independent rays at both candidate walls of every corner verify the deterministic alternating X/Y selection at equality, as predicted by the pinned wedge's counter-clockwise tie around +Z, and complementary shorter choice. Volume, full floor, closed stock, feature and separate witness survive cutter diameter edits and saved reopening. The previous 15 cases remain green. Equal wall behavior is established for the measured root rectangular pocket; arbitrary corner axes, curved/tangent blend cases and a public CNC contract remain unverified/unapproved.
