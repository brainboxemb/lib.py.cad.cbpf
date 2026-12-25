# Change Request 0464 — Applied pattern replay

Status: maintainer approved audit and correction, 2026-12-25.
Baseline: DEV `65940a99031c01b5792153838997848739eaa6a1`, SolidCraft 0.61.0.
Issues: #475, #947; related #988 and #483. Consumer: catalog PR #671.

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

A direct applied join is a command that joins material to the exact receiver, with no independent tool operand. Selection is based on the applied Boolean operation and exact planned span, not the original primitive or profile class. For an immediate consuming Combine join, retain the bounded default linear row (start, unreversed, no omissions); use the exact consuming command, never the temporary tool or its Draft feature. Earlier joins after transforms, arbitrary consuming groups and unsupported extent/ownership combinations remain explicitly refused. Grouped direct joins still require a complete supported selected history and bound commands; no general permission for feature mirrors. Preserve the existing direct cylinder symbolic-move and drafted cut-row mirror paths until their separate ownership contracts can be retired with evidence.

## Source and caller impact

| File | Code element | Change |
| --- | --- | --- |
| backend/solidcraft/pattern_sources.py | is_eligible_additive_source, is_immediate_additive_pattern, is_immediate_feature_pattern | Replace concrete seed-class filter with exact immediate Boolean join predicate. |
| same | is_eligible_additive_group, symbolic_cylinder_join_chain, moved_cylinder_chain, is_drafted_cut_row_mirror | Preserve the existing mirror/group and ownership boundaries; the pattern route may use the common direct-join admission but must not widen mirrors accidentally. |
| backend/solidcraft/translators/patterns.py | plan_pattern | Resolve the existing planned span, check bound material operation, and allow consuming Combine only for the stated row. Remove Draft-specific admission from the pattern route. |
| same | emit_pattern, _unqualified_pattern | Unchanged: common wire quantities, observed feature IDs and refusal. |
| backend/solidcraft/translators/booleans.py | plan_boolean | For an exclusively selected, unshifted, unnamed finite detached sketch join, use the existing receiver-bound extrusion route rather than a separate tool. Preserve special sheet, attached face, reference extent, copy and presentation rules. |
| same | _emit_face_extrusion, _apply | Reuse unchanged. The latter remains the ordinary fallback for separate tool ownership. |
| backend/solidcraft/translators/plan.py | resolve_feature_spans, has_applied_feature_targets | Reuse unchanged; exact receiver spine and explicit consuming index. |
| backend/solidcraft/translators/shape.py | ShapeTranslator._realize, _realize_geometry, validate_pattern_tool_uses, _CopyPlan.collect, _PlanContext | Inspect callers; retain existing exact feature span recording, ownership and direct primitive lowering. No new registry or manager. |
| backend/solidcraft/translators/transforms.py | feature mirror route | No expansion; existing consuming cut-row exception unchanged. |
| backend/solidcraft/translators/extrude.py, sketch_features.py | extrusion and section translators | Reuse existing translators, no geometry-type branches in pattern planning. |
| backend/solidcraft/commands/pattern.py, executors/solid.py | command and feature name binding | Preserve observed identity and cardinality checks. |
| frontend, IR, public API signature | all | No changes. |

The operation and placement checks remain in the current owners; no parallel operation registry, shape inheritance redesign, model-specific primitive or per-copy loop is introduced.

## Verification and acceptance

- Update the existing additive scope verification only where the approved contract changes: direct box and linear cylinder are positive witnesses, not unsupported cases. Retain the earlier-move and Boss negative cases. Keep group negative tests for incomplete or unsupported material dependencies and existing Draft row negative cases.
- Add neutral plan cases for detached finite Path2D extrusion, box and cylinder, linear and rectangular modes; assert one exact selected feature, same target and no independent tool for direct joins. Add consuming Combine row witness and preserve the existing named/composed cut, group, Draft and mirror tests.
- Add public SolidCraft tests for direct box, cylinder, rounded/straight sketch-extruded key, grouped join/cut, and consuming Combine row, covering initial volume, one closed receiver, exact source command, saved count/pitch edits and reopen. Check representative circular/path direct sources separately if admitted by the same plan rule.
- Keep existing tests and qualification gates. Update the linear/rectangular/circular/path API descriptions and BKS-SC-SOLPAT-ADDITIVE / verification records to match the measured boundary, not a promise of universal backend coverage.
- Run focused feedback, then complete configured Ready qualification. Record exact runs and remaining unverified modes in the PR and completion review. Do not mark accepted or promote the catalog dependency until exact evidence passes. No separate milestone allocation in this change.
