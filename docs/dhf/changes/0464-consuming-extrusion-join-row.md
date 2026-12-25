# Change Request 0464 — Linear repetition of an applied extrusion join

**Status:** Approved for bounded implementation by maintainer, 2026-12-25.
**Category:** Functional composition and backend design correction.
**Baseline:** DEV `65940a99031c01b5792153838997848739eaa6a1`, S185; SolidCraft 0.61.0.
**References:** [#475](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/475), [#947](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/947), [bathroom shelf PR #671](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/671).

## Problem and scope

The existing operation reference identifies the exact applied join, but the
SolidCraft planner admits a linear consuming Combine only when the author
used Draft. An ordinary detached sketch extrusion joined to a receiver is
refused before its command plan can be inspected. This is a CBPF restriction;
the corresponding SolidCraft behavior for an undrafted extrusion still
requires measurement. The previously accepted drafted-tool case proves that
a consumed independent tool is not inherently incompatible with a feature
pattern.

This change covers one small, reviewable slice: an immediate, single-source,
start-aligned, unreversed linear row without omissions, repeating the
consuming join of a finite one-sided detached extrusion. Include a plain
rectangle and a nonrectangular closed path as independent witnesses. Keep
the existing drafted-tool behavior. No public signature, neutral IR,
serialization, active step, runtime or catalog dependency changes.
Do not extend the group, mirror, circular, path, rectangular or earlier
operation contracts in this change. Do not remove unrelated eligibility
checks. Ordinary patterned-operand composition remains #483.

## Design

The public Shape3D operation and its exact operation reference remain the
source of truth. Classify the requested row and selected receiver history
first; do not make admission depend on the 2D profile class. Realize the
existing Boolean plan, resolve the exact feature span using the existing
planner, then validate the realized operation before emitting a pattern.

```mermaid
flowchart LR
  A["BodyPatternIR: exact operation reference"] --> B["plan_pattern: row eligibility"]
  B --> C["plan_boolean: existing join plan"]
  C --> D["resolve_feature_spans"]
  D --> E["validate consuming Combine and tool producer"]
  E --> F["emit_pattern: exact feature command index"]
  F --> G["executor: observed feature name"]
```

For the new case the command plan is Box (receiver), Extrude (tool),
Combine(join, consume tool), Pattern (one feature index referencing
Combine). Do not select the tool's extrusion as the repeated feature.
Do not create a second source index, reconstruct copies, use a Python loop
or change the Boolean lowering. The tool producer must be an ordinary
single-sided finite ExtrudeCommand with no taper or reference extent;
the existing Draft case retains its existing eligibility. The command
contract, not the sketch entity class, is the admission boundary.
A pattern that cannot bind its exact target or whose tool producer is
outside this measured scope must continue to fail closed. No arbitrary
Combine support is claimed.

### Exact code delta

| File / element | Intended implementation |
| --- | --- |
| `src/cbpf/backend/solidcraft/pattern_sources.py::is_immediate_join_row` (new) | Return true only for one exact selected current Boolean join and the existing default linear row restrictions. No checks of its tool geometry. |
| Same file: `is_drafted_join_pattern` | Reuse the new row predicate and retain existing Draft application check; leave the cut-row mirror predicate intact. |
| `src/cbpf/backend/solidcraft/translators/patterns.py::plan_pattern` | Admit the exact immediate join row for command planning; keep legacy cut/revolve, group and immediate-feature checks. After exact span resolution require one command, current receiver and a qualified consuming join for the new path. |
| Same file: `_consuming_join_supported` (new private helper) | Require a join Combine, scalar receiver and tool keys, and an earlier tool producer. Existing qualified Draft path remains permitted; new path requires a finite one-sided, non-tapered, non-reference ExtrudeCommand with operation=new. No profile-type enumeration. |
| Same file: `has_applied_feature_targets` call | Pass the exact consuming command index only after the above check. Keep its default rejection of other tool-consuming commands. |
| `tests/unit/backend/solidcraft/test_applied_pattern_plans.py` | Add neutral IR cases for rectangle and closed trapezoid; assert the exact four-step plan, consumed tool and selected Combine index. |
| `tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py` | Add separate neutral IR integration cases for an ordinary rectangle and trapezoid join. Check measured geometry, feature identity, absence of temporary bodies, and saved count/pitch/height edits. Retain all Draft assertions. |
| `docs/dhf/specifications/backends/solidcraft/solid-patterns.yml` | Add explicit bounded extrusion-join capability, not a blanket claim. |
| `docs/dhf/verification/features/solid-patterns.yml` | Add planning and SolidCraft execution criteria for the new capability. |
| `api/modeling/features/shape-linear-pattern.yml` | Explain the bounded consuming extrusion join and preserve other documented limits. |
| `build.yml` | Branch-owned feedback request only; never change ci.yml or acceptance scope. |

### Elements reviewed and deliberately unchanged

- `Shape3D.linear_pattern`, `BodyPatternIR`, operation reference and receiver history: existing neutral source identity is sufficient.
- `translators/booleans.py::plan_boolean/_apply`: the ordinary detached extrusion already produces a consuming Combine.
- `translators/shape.py::_realize` and `_CopyPlan.collect`: already record demanded feature command indices.
- `translators/plan.py::resolve_feature_spans/has_applied_feature_targets`: already enforce exact owner history and scoped consumption.
- `commands/combine.py::CombineCommand`, `commands/pattern.py::PatternCommand`, `executors/solid.py`: existing observed tool and feature binding are reused.
- No edits to previous rejection tests, grouped source policy, mirrors, or historic snapshots.

## Acceptance and stop boundary

1. A neutral exact row using a detached ordinary extrusion is refused on
   the baseline and plans correctly with the candidate. Existing out-of-scope
   primitive, earlier-operation, group and Draft rejection tests remain.
2. Execute both independent witnesses on the pinned SolidCraft runtime.
   One closed receiver, no tool body, one exact Combine feature repeated,
   correct volume, bounds and stations. Verify after reopening and edits
   to count (including one), pitch and extrusion height.
3. Review the exact product diff and run focused unit/backend feedback,
   followed by existing complete qualification before integration.
   A failed SolidCraft witness is a blocker, not grounds to widen the
   rule or weaken the expected result.
4. Record observed run links in the PR and completion review. Leave broader
   additive patterns and #483 open. No promotion or new numbered step.
