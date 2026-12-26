# Change 0469 — Geometry-independent applied operation composition

**Proposed milestone:** S187 (S186 is closed).
**Baseline:** v0.2.2, DEV `824feb8da72ef0340e55e20b1313a0e03070466c`,
immutable S186 `c24293ff2ef2b66966aec73e04caa7cc39e80821`.
**Issues:** #1178, #475, #947, #988.
**Status:** Implemented and primary-qualified candidate on the isolated S187 branch. Full primary candidate 51956003443 passed. Permanent step acceptance is not yet claimed.

## 1. User-visible objective

A designer joins a locating key to a jaw, cuts a bore through a raised
post, or applies an edge treatment. A repeat should select the exact
authored operation and preserve the receiving solid. The designer should
not have to know whether a key was built with Box, a sketch extrusion,
Loft or a later supported geometry operation.

- Keep existing body patterns, applied patterns and mirrors and their
  source arguments, quantities, alignment, omissions and named selectors.
- Use one source selection and feature-span contract for linear,
  rectangular, circular, path and feature mirror.
- Keep shape-specific construction in the existing geometry translators.
  A geometry translator may reject an unsupported extent, placement or
  native command. Generic repeat admission must not inspect seed geometry.
- Distinguish a valid authored operation from a repeatable native
  feature and from a successful regeneration. Do not equate any two.
- Keep exact identity, owner, operation order, native feature membership,
  result cardinality, save/reopen and independent geometry checks.
- No separate public repeat API, new neutral IR fields, duplicate history
  registry, per-copy Python loop, approximated geometry or hidden body copies.

Illustrative desired usage, not new syntax or a support claim:

~~~python
jaw = jaw + key
jaw = jaw.linear_pattern(
    key, count=dovetail_count, spacing=pitch_mm,
    direction=Axis.Y, alignment="center",
)
~~~

The same calls should work with a supported lofted key without a Loft case
in the pattern planner. #988 supplies the actual clamp use case; its
matching socket cut must be tested separately.

## 2. Current source audit (exact baseline)

| Owner and current symbol | Defect or existing responsibility |
| --- | --- |
| `ir/operations/history.py:ShapeOperationCollection.resolve_refs, is_pattern_source, lineage_of` | Existing neutral exact identity, receiver and relation. Reuse, do not add another selection registry. |
| `pattern_sources.py:is_immediate_additive_pattern` | Singular immediate Boolean join check. Relation/continuity and identity are sufficient for this semantic decision. |
| `is_eligible_additive_source, is_eligible_additive_group` | Cylinder and attached Extrude exceptions; group admission conflates geometry and operation order. Also shared with shell lineage. |
| `is_cut_or_revolve_pattern` | History restricted to Boolean/Hole and explicit direct Revolve join; different semantics for equivalent realized joins. Preserve proven earlier-cut behavior. |
| `is_drafted_cut_row_mirror, _drafted_application` | Draft(Box/selected Extrude) guard precedes an already exact Combine cut / PatternCommand validation. The latter is the meaningful native contract. |
| `translators/patterns.py:plan_pattern` | Pre-realization shape guards, then several separate span/target checks. Body-pattern terminal-set branch is a different contract and stays intact. |
| `translators/transforms.py:plan_transform` | Separate feature-mirror eligibility using the same cylinder group whitelist. Body mirror and rigid transforms are not part of this change. |
| `translators/plan.py:resolve_feature_spans, has_applied_feature_targets` | Existing exact, distinct, ordered spans on a scalar receiver chain. Binding does not itself prove a command can regenerate. |
| `translators/shape.py:_CopyPlan.collect, _realize, _PlanContext` | Collects repeat demand and realized feature indices. Operation/command consistency validation already checks the actual operation and target. Keep this ledger. |
| `pattern_sources.py:symbolic_cylinder_join_chain, moved_cylinder_chain` / `shape.py:validate_pattern_tool_uses, _realize_geometry` / `booleans.py:plan_boolean, _moved_cylinder_center` | Geometry-specific symbolic placement before repeat selection; the same move helper also serves #483. Relocate geometry-specific handling, do not extend #483 here. |
| `booleans.py:plan_boolean, _composed_cut_leaves, _emit_face_extrusion` | Direct vs consuming material lowering; detached extrusion currently depends on singular pattern demand. Composed cut has a bounded geometry-specific decomposition. Realize actual owned spans; do not broaden decomposition without evidence. |
| `translators/sketch_features.py:SectionFeaturePlanner.direct` | Existing registered Loft/Revolve translators already emit a receiver-bound join/cut. No new Loft dispatch needed in generic repeat planning. |
| `results.py:has_direct_pattern_feature_result` / `executors/solid.py` | Schema-backed response optimization and exact feature handle observation. Loft is absent from the fast-path list; that alone does not establish a Loft restriction. |
| `shell_faces.py` | Physical face-lineage guard currently imports two repeat eligibility functions. Face survival is a separate observed topology contract. |

The S186 patch removed the singular immediate join whitelist, not the
remaining group, mirror, placement and topology dependencies above.

## 3. Target ownership and class relationships

~~~mermaid
classDiagram
    Shape3DIR --> Shape3DOperationIR : producer
    Shape3DOperationIR --> Lineage : existing lineage()
    Shape3DIR --> ShapeOperationCollection : operations
    ShapeOperationCollection --> Shape3DIR : exact snapshots
    PlanContext --> PlannedCommand : realized indices
    PlannedCommand --> Command : native operation
    ShapeTranslator --> PlanContext : existing ledger
    ShapeTranslator --> PrimitiveTranslator : geometry lowering
    ShapeTranslator --> SectionFeaturePlanner : section lowering
    PatternPlanner ..> PlanContext : resolve exact spans
    FeatureMirrorPlanner ..> PlanContext : resolve exact spans
    PatternPlanner ..> RepeatAdmission : shared pure functions
    FeatureMirrorPlanner ..> RepeatAdmission : shared pure functions
    RepeatAdmission ..> Lineage : semantic relation
    RepeatAdmission ..> PlannedCommand : bound target and tool
    CommandExecutor --> Command : execute and observe
~~~

PatternPlanner, FeatureMirrorPlanner and RepeatAdmission in this diagram
are responsibilities, not proposed new classes. The existing functions
and PlanContext remain the implementation. No additional operation store.

| Layer | Knows | Does not know |
| --- | --- | --- |
| Frontend / IR | Exact authored selection, relation, receiver continuity, ownership | SolidCraft feature names or capability |
| Geometry translator | Concrete geometry, dimensions, placement, native creation/application | Pattern kind as a seed-class admission rule |
| Generic repeat planning | Selection, operation span, receiver, native command kind, repeat quantities | Box/Cylinder/Extrude/Loft/Draft seed class |
| Command / native observation | Command binding, response contract, actual feature identity, material effects | Alternative modeled geometry |
| Shell / topology | Actual retained face identity, lineage and unique observed correspondence | Whether a seed type is in a pattern whitelist |

## 4. Proposed internal function contracts

Retain public signatures and neutral serialization. The following internal
signatures are design proposals; final names must follow existing module
conventions. Prefer replacing current helpers over parallel interfaces.

~~~python
# pattern_sources.py: pure semantic checks, no concrete seed classes
def selected_relation(node: Shape3DIR) -> Relation | None: ...
def is_complete_applied_suffix(
    receiver: Shape3DIR, sources: tuple[Shape3DIR, ...]
) -> bool: ...

# translators/plan.py: existing exact span resolution, unchanged signature
def resolve_feature_spans(
    context: PlanContext, receiver: int, sources: tuple[Shape3DIR, ...]
) -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]: ...

# pattern_sources.py or existing plan owner: shared post-realization admission
def validate_repeat_sources(
    context: PlanContext,
    receiver: int,
    sources: tuple[Shape3DIR, ...],
    spans: tuple[tuple[int, ...], ...],
    *,
    repeat: BodyPatternIR | FeatureMirrorIR,
) -> None: ...

# existing PlanContext: selection demand includes every selected join;
# no new index or change to the public frontend
def is_pattern_source(self, node: Shape3DIR) -> bool: ...
~~~

The helper must not call context.realize, emit a command, mutate selection,
or infer a feature from name/geometry equality. Use the actual span already
resolved by PlanContext. Existing unsupported-operation diagnostics remain
the caller's responsibility. If native repeat capability requires a
command-specific restriction, keep it in the command/adapter contract
and record evidence. Do not add a per-geometry capability table.

### Selection and admission algorithm

1. Resolve exact original source snapshots through the existing receiver
   lineage. Reject foreign, duplicate, ambiguous, unapplied and boundary
   crossing references before CAD execution.
2. Collect selected operation demand for all applied repeat consumers.
   Use the same demand for groups and mirrors when lowering a selected
   join. Preserve explicit copy dependencies, names, tool presentation,
   material ownership and suppression.
3. Realize the receiver once. Reuse the material lowering path for
   primitive, section and extrusion features. Record the actual feature
   span; do not record a standalone tool creation as an applied feature.
4. Resolve all spans with `resolve_feature_spans`; ensure distinct
   indices on the exact receiver chain. An applied operation can map to
   multiple commands. Preserve the entire span in authored order.
5. Validate relation versus actual native command, binding, single
   receiver role and tool ownership. A direct applied feature has a
   bound receiver and no independent tool. A consuming Combine has an
   exact tool and a distinct observed native feature; keep its proven
   default linear row boundary until wider native evidence exists.
6. For a dependent group, require complete selected join → downstream
   cut/modifier history (the existing measured positive group). Do not
   silently repeat an unrelated earlier cut or skip an intervening
   operation. Existing cut-only groups and earlier cut paths remain
   valid; do not impose the join-group rule on those.
7. For the consuming-cut mirror exception, require exact two selected
   operations, cut then its own default linear row, YZ plane, exact
   Combine cut, single spans, PatternCommand feature_sources containing
   the cut and repeat target equal to the cut. Replace the Draft seed condition with that exact command contract;
   include the independent non-Draft witness in ordinary verification.
8. Emit one native repeat; bind the actual selected feature handles.
   Native success must include expected material results. A valid plan
   is not sufficient evidence for saved regeneration.

For earlier joins, standalone immediate feature mirrors, non-default
consuming rows, other group modes and intervening operations: investigate
separately. Implement the common rule and verify new behavior in the normal test
suite; do not describe an untested guard as an engine limitation.

## 5. Lowering and topology follow-through

### Placement and direct material application

Use the existing PrimitiveTranslator/PrimitiveCommand and primitive
placement APIs, not a second primitive dispatch. Move the symbolic move
chain composition into the existing placement/primitive owner. The walk
must preserve unannotated, exclusive, owner-local translation identity
and compose ScalarXYZ without evaluating parameters. A typed primitive
translator remains responsible for whether its actual command can accept
that symbolic placement. Existing cylinder-specific support can remain
inside that owner until additional primitive translations are measured;
the generic repeat planner cannot choose a cylinder route. Audit both
applied and ordinary patterned-tool callers of the old helper; maintain
the #483 behavior and diagnostics, without accepting new ordinary-tool
compositions.

For finite detached Extrude, retain exact extent, plane, support and
presentation conditions of the geometry translator. Move the choice
of direct receiver-bound lowering out of the singular pattern-kind
predicate. Selected joins need correct receiver identity, including when
ordinary union could reverse the receiver. Do not globally change
unselected union history. The existing SectionFeaturePlanner.direct
already implements direct Loft and Revolve; use it unchanged unless
native evidence shows a real lowering flaw. No new Loft branch in
patterns.py or transforms.py.

### Feature identity

`PlannedCommand.pattern_source` flags a demand, not a fabricated handle.
`feature_identity` and existing observed feature lookup must validate
the actual selected feature. The fast-path response list in results.py
is a schema capability, not a repeat admission list. Check Loft's real
reply and use the existing observed-name path if it supplies an exact
feature; only expand the fast path if the actual schema supports it.
Keep all missing/duplicate/foreign identity and body-effect diagnostics.
Do not use the most recent feature or label as a substitute.

### Shell face lineage

Do not replace the old shell predicate with unconditional True.
Move the retained restriction into shell_faces.py, separate from repeat
admission, and use existing Lineage, current native face observation
and unique matching. Require evidence that a shell face survives after
the new operation; ambiguous or removed faces remain rejected. If new
face mapping needs separate topology changes, keep the old behavior
in the topology owner and document the limitation rather than putting
the seed test back in repeat planning.

## 6. Implementation verification and test design

S186 evidence is the control, not new verification:
[primary 51924852687](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51924852687),
[Extended 51925948201](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51925948201).
SolidCraft CLI 0.61.0 and immutable image digest remain pinned. Use the
existing native test fixtures and targeted feedback; no new runtime
or consumer modifications.

| Case | Independent expectation | Baseline / action |
| --- | --- | --- |
| Direct joined cylinder, box, detached rounded extrusion, four pattern modes | One receiver, exact feature; known station and independent volume after count/pitch edits and reopen | S186 direct rows and cylinder modes are controls; other combinations unmeasured |
| Join followed by through cut and rim chamfer | One complete span in correct order, two stations, bore and rim geometry preserved | Existing cylinder group rectangular/mirror control |
| Equivalent joined box and detached extruded post with through cut | Same group selection and command admission as cylinder; independently calculated volume and bores | New rectangular/mirror witnesses; compare linear group separately |
| Lofted dovetail join and matching socket cut, #988 | Center-aligned row count 2 → 3 → 2, pitch edits, expected section widths/centers, one jaw or base, no interference | New actual native witness using existing Loft translator; join and cut verified independently |
| Consuming join row and consuming cut + its mirror | Exact Combine feature, tool gone, same receiver, edit/reopen | Existing moved-extrusion and drafted controls; new non-Draft cut + row mirror before generalization |
| Symbolically moved primitive | Preserve expressions, positions and original ownership; no separate surviving tool | Existing S160 cylinder control; check Box only if translator supports symbolic center |
| Earlier cut and recursive repeat, omission, count=1 | Preserve known source and member behavior; never accidentally repeat whole body | Existing regression matrix |
| Foreign/duplicate/unapplied, incomplete group, intervening move, wrong mirror row, terminal or multi-body result | Existing explicit errors, no CAD execution for invalid plan | Retain negatives; only change outcome of a specific case after native proof |
| Shell face after repeat | Unique observed inner face or explicit refusal; no wrong face selection | Existing S186 shell lineage test; independent topology tests |
| Boss and any native failure | Capture actual command/error/feature observation, pinned version and minimal model; classify engine refusal versus CBPF lowering | Historical Boss 0.54.1 refusal is not fresh 0.61.0 proof; no Boss feature expansion assumed |

The existing S186 group negative for "box" and "linear-cylinder"
constructs a cut **before** the selected join, unlike the measured
join→cut group. It is not proof that Box or a linear dependent group is
unsupported. Retain incomplete-group and intervening-operation negatives. The
existing rectangular cut-then-cylinder-join positive establishes a
second accepted order. A rectangular cut-then-box-join now has the
same semantic contract; replace its old seed-class negative with an
explicit positive plan and independent geometry test. Linear join groups
remain outside the initial group-mode contract.

### Exact test and documentation owners

| Existing file | Work |
| --- | --- |
| `tests/unit/backend/solidcraft/test_applied_pattern_plans.py` | Parameterize actual applied command/receiver role, including Loft; assert same source indices and no independent tool. |
| `test_multi_command_feature_spans.py` | Retain composite cut and modifier spans and dependent join/cut group; parameterize equivalent producer and shared mirror path. |
| `test_unqualified_pattern_sources.py` | Retain incomplete/misordered group and earlier-transform negatives; separate unsupported geometry lowering from selection failure. |
| `test_drafted_tool_repeat_plan.py` | Retain existing consuming and wrong-row negatives; verify equivalent non-Draft command contract. |
| `tests/integration/backend/solidcraft/test_adapter_feature_spans.py` | Extend dependent join/cut group native test with independent box and extrusion geometry; retain cylinder/chamfer witness. |
| `tests/integration/forge/test_applied_additive_pattern_native.py` | Direct saved row/mode, shell and consuming join controls. |
| `tests/integration/forge/test_public_drafted_tool_repeat.py` | Existing consuming join/cut and row mirror witness. |
| New focused public Loft pattern test in existing forge test package | Exact #988 key/socket behavior using normal public API, independent geometry and saved count/pitch. No catalog dependency change. |
| API pattern and feature-mirror definitions; `docs/dhf/specifications/backends/solidcraft/solid-patterns.yml`, `docs/dhf/verification/features/solid-patterns.yml` | Reconcile only measured capability changes; maintain requirement/test IDs and existing rejection contracts. |

Production Forge comparison remains pinned to
`0baee90cba948910821673293c2c58b8c58673f5` as used by S186.
Existing S176 comparison retains the spacing contract; the historical
comparison does not establish parity for these exact applied groups or
Loft replay. No production parity or new execution result is claimed.

## 7. Detailed implementation pseudocode

The maintainer clarified that ordinary implementation and verification
are sufficient; no separate feasibility gate is required.

### 7.1 Semantic source policy (pattern_sources.py)

~~~python
def selected_relation(node):
    link = lineage_of(node)
    return link.relation if link and link.continuity == SAME else None

def material_history_contains(receiver, selected):
    for node in receiver_history(receiver):
        if selected_relation(node) not in (JOIN, CUT):
            return False
        if node is selected:
            return True
    return False

def dependent_join_suffix(receiver, join, selected):
    members = identity_set(selected)
    has_cut = False
    for node in receiver_history(receiver):
        if node not in members:
            return False
        if node is join:
            return has_cut
        if selected_relation(node) == CUT:
            has_cut = True
        elif selected_relation(node) != MODIFIER:
            return False
    return False

def allows_selection(repeat, sources):
    if no sources: return body_pattern_only
    if pattern and single:
        return applied_repeat(source) or (
            relation in (JOIN, CUT) and material_history_contains(receiver, source)
        ) or (relation == MODIFIER and source is receiver)
    if pattern and multiple:
        for join in selected joins:
            require rectangular and (
                join is receiver or dependent_join_suffix(receiver, join, sources)
            )
        return True
    if mirror:
        for source in sources:
            require relation in (CUT, MODIFIER) or applied_repeat(source) or (
                relation == JOIN and (
                    source is receiver and single
                    or dependent_join_suffix(receiver, source, sources)
                )
            )
        return True
~~~

Existing rectangular cut-then-immediate-join order remains supported;
the group rule is about operation history, not tool geometry. The
existing symbolic cylinder grid ownership restriction stays in the
primitive placement lowering, not the selection predicate.

### 7.2 Shared native plan admission (translators/plan.py)

~~~python
def validate_repeat_sources(context, receiver, sources, spans, *, repeat):
    # resolve_feature_spans has already validated distinct, exact
    # indices on one receiver history, including complete multi-command spans.
    indices = sorted(flatten(spans))
    if pattern and single:
        relation = selected_relation(source)
        if relation in (CUT, JOIN) and material_history_contains(repeat.source, source):
            if relation == CUT:
                if len(indices) > 1 and repeat.kind != "rectangular":
                    raise existing_composed_cut_error
                # Preserve the already-supported singular cut contract,
                # including a consuming Combine. No unrelated tool allowed.
                return all(bound_target and (no_tool or exact_cut_combine))
            require len(indices) == 1
            require actual command.operation == "join"
            if tool:
                require exact Combine join and immediate default linear row
            return bound_target
        require len(indices) == 1
        require index == receiver or is_applied_repeat(source)
        return has_applied_feature_targets(context, indices)
    if mirror and exact_consuming_cut_row_structure:
        if actual single cut span and repeat span are the matching
           Combine cut and PatternCommand on that same cut:
            allow that one consuming cut index
    return has_applied_feature_targets(context, indices, allowed_consuming_index)
~~~

The two callers retain their established unsupported-operation
diagnostics. The helper is pure; no realization, emission or alternate
geometry selection occurs here. Ordinary body-pattern/complete-set
branches remain unchanged. The command ledger already validates native
operation identity before storing spans.

### 7.3 Demand and placement

~~~python
_CopyPlan.collect:
    for source in pattern_or_mirror.feature_sources():
        pattern_sources.add(id(source))
    # Existing bounded native placement lowering:
    if BodyPatternIR:
        chain = repeat_join_placement_chain(geometry)
        if chain: repeat_join_placements[id(geometry.source)] = chain

plan_boolean:
    if repeat_join_placement is present:
        validate exclusive owner / unannotated tool
        seed, center = moved_primitive_center(chain, position)
        return context.apply_primitive(seed, position, "join", receiver, center=center)
    # Existing geometry-specific lowering stays in Boolean/section translator.
    if join and context.is_pattern_source(shape) and finite_detached_extrusion:
        return existing_receiver_bound_extrusion(...)
    if ordinary_reverse_join_optimization and not context.is_pattern_source(shape):
        return existing_reverse_join(...)
    return existing_material_application(...)
~~~

Remove the duplicate additive_pattern_sources set and context method.
The ordinary #483 path still uses the original bounded cylinder-chain
contract. Move the placement helpers to the primitive translator owner;
the geometry-specific implementation is intentionally retained there.
The shell topology guard retains its original measured restrictions
locally, separate from generic repeat admission. The response fast path
is not changed until an actual command-contract issue is observed.

### 7.4 Implementation sequence and expected diff

| File | Exact change |
| --- | --- |
| pattern_sources.py | Replace seed checks with relation, suffix and repeat structure helpers; retain empty-repeat calculation. |
| translators/plan.py | Add shared post-realization admission, reuse resolve_feature_spans and has_applied_feature_targets. |
| translators/patterns.py | Replace pre/post guard block with shared semantic and native checks. |
| translators/transforms.py | Replace separate mirror checks with same helpers. |
| translators/primitives3d/primitive.py | Own existing bounded moved-cylinder placement recognition and scalar offset composition. |
| translators/shape.py | Remove redundant additive demand, use single selected-source set and existing ownership validation. |
| translators/booleans.py | Use selected-source demand for receiver-bound joins, import moved placement center helper. |
| shell_faces.py | Own retained topology-specific eligibility without importing repeat admission. |
| tests | Adapt only changed demand/seed-class contracts; add independent Loft and equivalent group witnesses; retain unrelated negatives. |

## 8. Implementation order and exit boundary

1. Complete the internal pseudocode and implement against the accepted
   S186 baseline. Run normal unit, integration and backend tests; inspect
   actual failures rather than requiring a separate feasibility phase.
2. Refactor common operation admission and span validation with existing
   positive/negative controls first. Replace producer-based repeat
   predicates, do not add competing ones. Then integrate measured
   capability changes.
3. Consolidate selection demand and receiver-bound lowering; relocate
   symbolic primitive placement and separate the shell topology guard.
   Preserve unrelated ordinary body-pattern and cut paths.
4. Validate the independent Loft extension without adding Loft cases
   in either repeat planner. Audit all old helper callers and imports
   against the target responsibility table. Any residual seed-based
   decision in generic repeat planning blocks architectural closure.
5. Reconcile API, specifications, verification and changelog for the
   actual measured functional change. Set ci.yml/build.yml to S0187
   only with the implementation candidate. Run complete Ready and
   permanent DEV qualification, extended checks, exact immutable
   snapshot and completion review. Leave S0186 and v0.2.2 unchanged.

The proposed S187 milestone covers the common applied pattern/mirror
contract. If evidence requires independently scoped geometry or topology
changes, record those separately and allocate a subsequent step when
approved; do not call a partial milestone the completion of #475.
No release or MAIN promotion is requested by this design.


## 9. Implementation evidence

The first implementation replaced the producer-dependent group and
mirror guards with the common relation/command-span admission. Eight
production modules changed (346 additions, 329 deletions). The redundant
additive demand set was removed. The existing command-response contract
already handles Loft through exact timeline inspection, so no additional
Loft condition was added.

- Initial static/type/format failures in 51953312695 and 51953726583
  were corrected. The architecture dependency test now restricts the
  generic source policy to semantic IR and pattern operation types.
- Native run 51953970462 passed all existing tests and the new
  dependent box/extrusion group witnesses. Its two new Loft tests failed
  the station check because the test incorrectly moved the original
  on an even centered row. The public center-alignment contract keeps
  the original fixed. The independent expectation was corrected to
  [0, pitch] for count two and [-pitch, 0, pitch] for count three.
- [Full candidate 51954861267](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954861267)
  on 4a21a4d0 passed static, 2,795 unit, 518 integration, 986 backend
  cases and generated-document validation. Both Loft join and cut
  saved count/pitch edits and the dependent non-cylinder groups passed.
- [Full candidate 51956003443](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956003443)
  on 1d8698df passed static, 2,795 unit, 518 integration and 990 native
  backend cases, including all four additional history and non-Draft
  consuming-cut witnesses. Generated documentation validation passed.
  The remaining changes after that run are documentation only.

The Loft witness is a two-section rectangular frustum, not yet the
complete #988 double-dovetail clamp consumer. The existing bounded
symbolic cylinder lowering is relocated, not generalized to all
primitive placements. Shell topology retains the existing proven
producer-specific mapping locally. Neither #475 closure nor new
ordinary body-pattern Boolean support is claimed.
