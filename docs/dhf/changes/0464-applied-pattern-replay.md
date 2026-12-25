# Change Request 0464 — Applied pattern replay

Status: maintainer approved audit and correction, 2026-12-25.
Baseline: DEV `65940a99031c01b5792153838997848739eaa6a1`, SolidCraft 0.61.0.
Issues: #475, #947; related #988 and #483. Consumer: catalog PR #671. Implementation: PR #1165.

## Problem and scope

- A row of identical extruded dovetail keys is ordinary applied-feature modeling. A model must not expand it into Python joins merely because its seed is a detached Path2D extrusion.
- R6/S185 unified operation identity and ownership, not replay eligibility. The backend still gates additive patterns by specific geometry classes. Both current DEV and catalog S159 have this restriction.
- One change: generalize the applied additive pattern route using the existing exact receiver, observed feature span and material binding. Preserve public syntax, neutral IR, existing pattern quantities, SolidCraft pin and existing body/occurrence patterns. Ordinary pattern-as-Boolean-tool (#483) and feature mirror expansion remain distinct contracts; do not claim their unresolved cases are fixed here.
- The SolidCraft 0.61.0 source at `4779e45a4dc7e81bded1b43a708281fc55cd3988` provides command-level evidence, not proof of this CBPF implementation: `crates/engine/src/cmd/patterns_tests.rs` tests `pattern_and_mirror_of_a_combine_combine_the_copied_tools`, `copies_of_a_join_that_merged_its_targets_join_the_merged_body`, `a_pattern_of_a_join_and_a_later_cut_keeps_the_original_cut`, `rectangular_pattern_of_a_join_on_a_hollow_part_copies_the_whole_boss`. A successful upstream test does not qualify every possible combination of operation, replay mode and edit.

## Design

```mermaid
classDiagram
  BodyPatternIR --> Shape3DIR : exact selected snapshots
  Shape3DIR --> OperationCollection : existing operation identity
  ShapeTranslator --> PlanContext : realize receiver
  PlanContext --> PlannedCommand : target, tool, feature span
  PlannedCommand --> Command : operation and material contract
  PatternCommand --|> Command
  CombineCommand --|> Command
  ExtrudeCommand --|> Command
```

```mermaid
flowchart TD
  A[BodyPatternIR.feature_sources] --> B[Check exact authored operation and owner]
  B --> C[Realize existing Boolean / feature plan]
  C --> D[resolve_feature_spans on receiver spine]
  D --> E{Direct bound feature or admitted consuming Combine?}
  E -->|yes| F[emit_pattern using exact indices]
  E -->|no| G[Explicit backend refusal]
  F --> H[Execution binds observed SolidCraft feature names]
```

A direct applied join is a command that joins material to the exact receiver, with no independent tool operand. Selection is based on the applied Boolean operation and exact planned span, not the original primitive or profile class. For an immediate consuming Combine join, retain the bounded default linear row (start, unreversed, no omissions); use the exact consuming command, never the temporary tool or its Draft feature. Earlier joins after transforms, arbitrary consuming groups and unsupported extent/ownership combinations remain explicitly refused. The existing supported grouped direct joins remain supported and still require the complete selected history and bound commands. Do not widen grouped or mirror eligibility as a side effect of admitting a singular direct join. Preserve the existing direct cylinder symbolic-move and drafted cut-row mirror paths until their separate ownership contracts can be retired with evidence.

## Source and caller impact

| File | Code element | Change |
| --- | --- | --- |
| backend/solidcraft/pattern_sources.py | is_immediate_additive_pattern, is_immediate_feature_pattern, is_drafted_join_pattern | Use the exact immediate Boolean join predicate for singular patterns; replace the Draft-specific pattern predicate with a consuming-join row check. |
| same | is_eligible_additive_source, is_eligible_additive_group, symbolic_cylinder_join_chain, moved_cylinder_chain, is_drafted_cut_row_mirror | Keep the existing rectangular-source predicate for grouped eligibility and shell lineage only. Keep the existing cylinder placement and Draft cut mirror checks. |
| backend/solidcraft/translators/patterns.py | plan_pattern | Resolve the existing planned span, check bound material operation, and allow consuming Combine only for the stated row. Remove Draft-specific admission from the pattern route. |
| same | emit_pattern, _unqualified_pattern | Unchanged: common wire quantities, observed feature IDs and refusal. |
| backend/solidcraft/translators/booleans.py | plan_boolean | For an exclusively selected, unshifted, unnamed finite detached sketch join, use the existing receiver-bound extrusion route rather than a separate tool. Preserve special sheet, attached face, reference extent, copy and presentation rules. |
| same | _emit_face_extrusion, _apply | Reuse unchanged. The latter remains the ordinary fallback for separate tool ownership. |
| backend/solidcraft/translators/plan.py | PlanContext.is_additive_pattern_source | Add the typed query used by plan_boolean; implemented by _PlanContext. |
| same | resolve_feature_spans, has_applied_feature_targets | Reuse unchanged; exact receiver spine and explicit consuming index. |
| backend/solidcraft/translators/shape.py | _CopyPlan.collect, _PlanContext | Distinguish exact immediate singular additive pattern demand from the existing combined pattern/mirror demand, using the existing copy plan. Expose a query for this demand to plan_boolean. No new owner or registry. |
| same | ShapeTranslator._realize, _realize_geometry, validate_pattern_tool_uses | Reuse unchanged exact feature span recording, ownership and direct primitive lowering. |
| backend/solidcraft/shell_faces.py | caller of is_immediate_additive_pattern | Retain the previous rectangular eligibility for shell face lineage; a broader pattern contract does not establish face survival. |
| backend/solidcraft/translators/transforms.py | feature mirror route | No expansion; existing consuming cut-row exception unchanged. |
| backend/solidcraft/translators/extrude.py, sketch_features.py | extrusion and section translators | Reuse existing translators, no geometry-type branches in pattern planning. |
| backend/solidcraft/commands/pattern.py, executors/solid.py | command and feature name binding | Preserve observed identity and cardinality checks. |
| frontend, IR, public API signature | all | No changes. |

The operation and placement checks remain in the current owners; no parallel operation registry, shape inheritance redesign, model-specific primitive or per-copy loop is introduced.

## Exact Python interfaces and implementation

The following is the proposed source-level change, not a new public interface. Existing function signatures remain unchanged unless explicitly listed. The catalog consumer in PR #671 uses a `Sketch("Male dovetail section", plane=Plane.YZ, offset=start_x)` with a closed Path2D and finite extrusion. The direct join must preserve this YZ sketch and its offset; a test using only an XY rectangle is insufficient.

### pattern_sources.py

Replace the existing two immediate predicates with these implementations. They return False for ordinary body patterns and groups rather than calling the singular resolver on them.

```python
def is_immediate_additive_pattern(pattern: BodyPatternIR) -> bool:
    """Identify a singular immediate authored join."""
    sources = pattern.feature_sources()
    applied = pattern.source.geometry
    return (
        len(sources) == 1
        and sources[0] is pattern.source
        and isinstance(applied, BooleanIR)
        and applied.operation == "join"
    )


def is_immediate_feature_pattern(pattern: BodyPatternIR) -> bool:
    """Identify an immediate modifier or additive application."""
    sources = pattern.feature_sources()
    return (
        len(sources) == 1
        and sources[0] is pattern.source
        and (
            isinstance(pattern.source.geometry, EdgeModifierIR)
            or is_immediate_additive_pattern(pattern)
        )
    )


def is_consuming_join_row(pattern: BodyPatternIR) -> bool:
    """Allow a consuming join only for the existing default row."""
    return is_immediate_additive_pattern(pattern) and _default_linear_row(pattern)
```

- Remove `is_drafted_join_pattern(pattern: BodyPatternIR) -> bool` and its import in patterns.py. Its replacement does not inspect DraftIR.
- Rename `_drafted_linear_row(pattern: BodyPatternIR) -> bool` to `_default_linear_row(pattern: BodyPatternIR) -> bool` and update both callers; retain its existing body exactly. Keep `_drafted_application(node: Shape3DIR, operation: str) -> bool` for the cut-row mirror only.
- Leave `is_eligible_additive_source(pattern: BodyPatternIR, selected: Shape3DIR) -> bool` and `is_eligible_additive_group(receiver: Shape3DIR, selected: Shape3DIR, sources: tuple[Shape3DIR, ...]) -> bool` unchanged for groups and shell lineage.
- Leave `symbolic_cylinder_join_chain(pattern: BodyPatternIR) -> tuple[Shape3DIR, ...] | None`, `moved_cylinder_chain(node: Shape3DIR) -> tuple[Shape3DIR, ...] | None` and `is_drafted_cut_row_mirror(mirror: FeatureMirrorIR, sources: tuple[Shape3DIR, ...]) -> bool` unchanged apart from the shared row helper name.

### plan.py and shape.py

Add one typed query to the existing planner protocol. Do not add a parameter to plan_boolean or any public shape method.

```python
# PlanContext (Protocol), plan.py
def is_additive_pattern_source(self, node: Shape3DIR) -> bool:
    """Whether a singular immediate applied pattern selects this join."""
    ...

# _CopyPlan (dataclass), shape.py — new field
additive_pattern_sources: set[int] = field(default_factory=set)

# _CopyPlan.collect(self, shape: Shape3DIR) -> None
# Inside the existing BodyPatternIR branch:
if is_immediate_additive_pattern(geometry):
    self.additive_pattern_sources.add(id(geometry.source))

# _PlanContext, shape.py
def is_additive_pattern_source(self, node: Shape3DIR) -> bool:
    return id(node) in self.copies.additive_pattern_sources
```

Import the immediate predicate in shape.py. The new set is a subset of the existing pattern_sources set, collected during the same dependency traversal. It tracks planning demand only, not another feature identity or result registry. The existing `is_pattern_source` query, copy dependencies, applied_results and command recording remain unchanged.

### booleans.py

Keep the existing `plan_boolean(shape: Shape3DIR, geometry: BooleanIR, position: tuple[float, float, float], context: PlanContext, translate: Callable[[ExtrudeIR], ExtrudePlan], *, sections: SectionFeaturePlanner, moved_cylinder: tuple[Shape3DIR, ...] | None = None, pattern_tool_chain: tuple[Shape3DIR, ...] | None = None) -> int` signature.

Insert this branch after existing face/reference extrusion handling and before the independent-tool fallback. All variables already exist in plan_boolean.

```python
if (
    geometry.operation == "join"
    and context.is_additive_pattern_source(shape)
    and isinstance(right_geometry, ExtrudeIR)
    and isinstance(right_geometry.source, SketchIR)
    and isinstance(right_geometry.source.plane, (Plane, ConstructionPlaneIR))
    and not right_geometry.is_unbounded
    and not right_geometry.has_extended_extent
    and position == (0, 0, 0)
    and geometry.right.position == (0, 0, 0)
    and geometry.right.name is None
    and geometry.right.feature_name is None
    and geometry.right.operation_name is None
    and geometry.right.material is None
    and geometry.right.appearance is None
    and not context.is_copy_dependency(geometry.right)
):
    left = context.realize(geometry.left, position)
    return _emit_face_extrusion(
        right_geometry, geometry.operation, left, shape.name, context, translate
    )
```

In the existing union receiver-reversal condition, add `and not context.is_additive_pattern_source(shape)`. Leave the other clauses unchanged. This preserves the authored receiver in the selected join. If direct extrusion guards fail, normal lowering still owns the operation and the consuming row check decides replay eligibility. A bare planar expression (`ExtrudeIR.source: Shape2DIR`) or moved tool is not covered by this new direct sketch branch; its existing realization and consuming-join eligibility remain applicable. No new planar translator is required.

### patterns.py

Keep `plan_pattern(shape: Shape3DIR, geometry: BodyPatternIR, parent: tuple[float, float, float], context: PlanContext) -> int` unchanged. Import `is_immediate_additive_pattern` and `is_consuming_join_row` in place of `is_drafted_join_pattern`. The current singular/group admission and exact-span resolution remain. In the existing singular non-cut/revolve block, after the current span length and receiver index checks, replace only the consuming-index logic:

```python
consuming_index = None
if is_immediate_additive_pattern(geometry):
    if getattr(seed.command, "operation", None) != "join":
        raise _unqualified_pattern()
    if seed.tool is not None:
        if not (
            isinstance(seed.command, CombineCommand)
            and is_consuming_join_row(geometry)
        ):
            raise _unqualified_pattern()
        consuming_index = feature_indices[0]
if not has_applied_feature_targets(
    context, feature_indices, consuming_index=consuming_index
):
    raise _unqualified_pattern()
```

`ShapeTranslator._realize` already verifies that the observed planned command's operation agrees with the selected BooleanIR and records the feature span. The additional check above explicitly enforces join replay at its point of admission. Recursive repeats and modifiers do not enter the immediate-join block.

### shell_faces.py

In `_shell_source(owner: Shape3DIR) -> ShellIR | None`, replace the import of `is_immediate_additive_pattern` with `is_eligible_additive_source`, and the call with `is_eligible_additive_source(geometry, geometry.feature_source())`. The existing one-reference guard makes the singular resolution safe. Preserve the remaining conditions unchanged.

### Updated class members

```mermaid
classDiagram
  class PlanContext {
    <<Protocol>>
    +is_additive_pattern_source(node: Shape3DIR) bool
  }
  class _PlanContext {
    +is_additive_pattern_source(node: Shape3DIR) bool
  }
  class _CopyPlan {
    +additive_pattern_sources: set~int~
    +collect(shape: Shape3DIR) None
  }
  PlanContext <|.. _PlanContext
  _PlanContext --> _CopyPlan : existing copies
```

No new public class, field, constructor argument, IR operation or backend command. The only new class field is internal planning demand and the only new method is the matching protocol query. The private row helper is renamed and the Draft-specific join helper is replaced.

## Implementation sequence

All production paths below are under `src/cbpf/`. Implement these steps together in this PR, not as separate changes.

1. **Identify the selected operation.** In `pattern_sources.py`, make `is_immediate_additive_pattern` recognize a single selected snapshot that is exactly `pattern.source` and is a `BooleanIR` with `operation == "join"`. Do not inspect the tool geometry for this singular admission. Keep `is_eligible_additive_source` as the existing restricted rectangular check for groups and shell lineage. Route `shell_faces.py` to that restricted check (with the exact selected snapshot). Keep the existing cylinder relative-move detection and the Draft cut-row mirror predicate. Remove `is_drafted_join_pattern` from the additive pattern path; the consuming-join row predicate checks the existing linear/start/unreversed/no-omission restrictions, not the Draft geometry.
2. **Plan the applied material operation.** `_CopyPlan.collect` already collects exact selected snapshot identities for both pattern and mirror. Record the immediate singular additive pattern demand as a subset in this same planning object and query it through `_PlanContext`. Do not treat a mirror-only demand as a reason to change a Boolean's lowering. In `plan_boolean`, after the existing section, face and reference extent paths and before the ordinary independent-tool fallback, admit a finite detached `ExtrudeIR` over `SketchIR` on `Plane` or `ConstructionPlaneIR` for that demand, only for a join with zero effective receiver and tool displacement, no tool name, feature name, operation name, material or appearance, no copy dependency and no extended or unbounded extent. Preserve the receiver and its naming. Reuse `_emit_face_extrusion` to translate the sketch and set operation to join; do not make a new extrusion translator. If any direct-lowering guard fails, preserve ordinary Boolean planning and let the pattern's separate consuming-command eligibility decide. Do not reverse receiver/tool order for an explicitly selected additive operation.
3. **Validate the realized operation.** In `plan_pattern`, use the existing singular admission, realize the receiver, and resolve the exact span using `resolve_feature_spans`. For an immediate join require one feature index equal to the realized receiver index and an actual command whose operation is join. A direct command has a bound target and no independent tool. A `CombineCommand("join")` with an independent tool is permitted only for the existing default linear row; pass only its exact index as `consuming_index` to `has_applied_feature_targets`. The latter remains unchanged. Do not select the tool's creation, extrusion, or Draft command. Cut/revolve, modifier, recursive repeat, grouped, body and occurrence paths retain their existing restrictions.
4. **Emit and bind.** Reuse `emit_pattern`, the existing quantity serialization and `ShapeTranslator._realize`'s exact applied-result span and operation validation. The executor continues to bind the observed SolidCraft feature identity and check material results. No public API, IR structure, new execution path or pin change.
5. **Verify and document.** Apply the test matrix below, review the actual changed callers and run the existing configured Ready gate. Change public capability descriptions only to the measured boundary.

### Expected command plans

Both the existing face-attached extrusion and proposed detached key extrusion take the same public selection route: the authored operand is resolved to the applied join snapshot by the existing history owner, its realized command is recorded by the existing shape planner, and the pattern uses the observed feature name returned by SolidCraft.

| Case | Expected plan (indices are illustrative) | Pattern feature indices |
| --- | --- | --- |
| Direct box or cylinder | 0: receiver; 1: primitive join, target 0; 2: pattern, target 1 | (1,) |
| Direct finite detached sketch extrusion, or existing attached extrusion | 0: receiver; 1: extrusion join, target 0; 2: pattern, target 1 | (1,) |
| Detached drafted tool, allowed default linear row | 0: receiver; 1: tool; 2: Draft on tool; 3: consuming Combine join, target 0, tool 2; 4: pattern, target 3 | (3,) |
| Earlier join after receiver move, foreign source, incomplete group, or consuming join outside the allowed row | Explicit source or backend error | No pattern |

For the first two plans there is no independent tool body. For the third, the tool is consumed by the ordinary Combine and must not survive as an extra result. Existing direct cut and recursive repeat plans are the comparison cases; do not rebuild them.

## Verification and acceptance

- Update the existing additive scope verification only where the approved contract changes: direct box and linear cylinder are positive witnesses, not unsupported cases. Retain earlier-move and Boss negative cases, existing grouped restrictions and Draft row negative cases.
- Add neutral plan cases for detached finite Path2D extrusion, box and cylinder, linear and rectangular modes; assert one exact selected feature, same target and no independent tool for direct joins. Add consuming Combine row witness and preserve the existing named/composed cut, group, Draft and mirror tests.
- Add public SolidCraft tests for direct box, cylinder, rounded/straight sketch-extruded key, grouped join/cut, and consuming Combine row, covering initial volume, one closed receiver, exact source command, saved count/pitch edits and reopen. Check representative circular/path direct sources separately if admitted by the same plan rule.
- Keep existing tests and qualification gates. Update the linear/rectangular/circular/path API descriptions and BKS-SC-SOLPAT-ADDITIVE / verification records to match the measured boundary, not a promise of universal backend coverage.
- Run focused feedback, then complete configured Ready qualification. Record exact runs and remaining unverified modes in the PR and completion review. Do not mark accepted or promote the catalog dependency until exact evidence passes. No separate milestone allocation in this change.

### Exact verification files and records

| File | Existing test or record | Planned change |
| --- | --- | --- |
| `tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py` | `test_new_selector_fails_closed_before_native_lowering`; `test_group_cannot_bypass_additive_scope`; `test_group_rejects_unsupported_composite_tool` | Move only box and linear-cylinder singular cases to positive plan tests. Retain earlier-cylinder and Boss refusals, group and unsupported composite refusals. |
| `tests/unit/backend/solidcraft/test_applied_pattern_plans.py` | `test_additive_pattern_binds_one_native_join`; `test_applied_span_requires_exact_bound_target`; `test_feature_span_identity_is_independent_of_label` | Extend the additive case with box and detached finite sketch, both linear and rectangular; assert exact receiver, one feature index, no tool and no Combine for direct cases. Add circular/path positive plans if admitted, and retain exact-span negatives. Test that mirror-only demand does not broaden the join contract. |
| `tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py` | `test_drafted_repeat_uses_exact_consuming_feature`; `test_drafted_join_rejects_unqualified_repeat`; `test_drafted_cut_mirror_requires_exact_own_row` | Retain these cases; add a non-Draft separate-tool join with the same consuming-index and row contract. Check that the ordinary tool creation is not selected. |
| `tests/integration/forge/test_applied_additive_pattern_native.py` | `test_applied_additive_pattern_native`; `test_shell_face_after_applied_additive_pattern` | Retain current four sources and shell lineage case; extend or add focused public witnesses for box, linear cylinder, detached straight and rounded closed Path2D on a nonzero-offset YZ sketch (matching PR #671), plus count/pitch edits and restoration. For new source profiles calculate expected section area independently of the translator. |
| `docs/dhf/verification/features/solid-patterns.yml` | VER-SOLPAT-ADDITIVE-SCOPE, VER-SOLPAT-NATIVE-ADDITIVE, VER-SOLPAT-GROUP-SCOPE, VER-DRAFT-REPEAT-SCOPE | Split positive and negative outcomes where needed; preserve existing group and mirror scope. Map new cases to explicit criteria and test IDs. |
| `docs/dhf/specifications/backends/solidcraft/solid-patterns.yml` | BKS-SC-SOLPAT-ADDITIVE, BKS-SC-DRAFT-REPEAT-JOIN | Describe direct material binding and the separate consuming-join row boundary; do not claim unmeasured geometry or modes. |
| `docs/dhf/specifications/features/solid-patterns.yml` | SPEC-SOLPAT-ADDITIVE | Existing generic applied-join contract stays unchanged. |
| `api/modeling/features/shape-linear-pattern.yml`, `shape-rectangular-pattern.yml`, `shape-circular-pattern.yml`, `shape-path-pattern.yml` | Public pattern limitations | Reconcile only the newly verified singular additive boundary. |

### Risks and exit criteria

- The old additive predicate also protects shell face lineage and grouped scope. Retain that predicate in those callers rather than assuming a pattern's success proves face continuity or group compatibility.
- The existing copy plan includes feature mirrors. Only explicit singular additive pattern demand may trigger the new direct extrusion lowering; do not change unrelated Boolean, feature mirror, or copy behavior.
- Receiver reversal, tool presentation, shared copies and consuming tools change material identity. Retain normal planning and refuse unsupported replay when the exact command is not eligible.
- A generic plan is not evidence that every SolidCraft command can regenerate. For each newly documented mode, observe one live receiver, feature identity, independent geometry and saved edits. Preserve all earlier qualification tests and exact failure diagnostics.
- Acceptance requires a single coherent source change and complete configured qualification; no catalog promotion from a planning-only result.
