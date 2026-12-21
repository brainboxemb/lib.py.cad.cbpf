# Object-model architecture audit — accepted S176

Date: 2026-12-15. Maintainer explicitly requested a renewed code audit
after clarifying that consistent object-oriented behavior and code quality
take priority over completing the SolidCraft feature catalogue.

Baseline: accepted DEV 08318a3c3c52d13a06a5858a110b8fd4207ad3f9,
tree ab5ef4fd735b1ca6f0b84725e27e1ce5ca940c2d (S176 plus accepted
documentation). Candidate S177 #1097 separately inspected at
e0b7c7a885f0601fd91d0b114ea064b8a4160052. No product implementation,
new public API, numbered step, CI change or merge is authorized by this
audit. Reconcile the original #477 audit (A1–A9, S98–S103 closeout)
and the S175 P3 exit review, rather than restart either program.

## Summary and method

Enumerated the complete active source tree: 245 Python files (117 backend,
50 frontend, 51 IR, 17 shared, 6 compilation, 4 application/package).
Reviewed the previous audit and closeout, the current plan and P3 exit,
and manually traced the central authoring, component/occurrence,
lineage, material ownership, transform, pattern, result planning,
execution, unit and selected datum/feature paths. The tree inventory
is complete; this is a targeted source audit, not a manual review of all
245 modules or a dynamic complexity measurement. No new tests executed.
Existing accepted and failing SolidCraft evidence is distinguished from
source findings below.

S173–S175 reduced product source by 114 net lines in nine Python files
(S175 exit review). S172 to current accepted S176 is +447/-463 in 15
product Python files (net -16). S177 candidate is +325/-98 in eleven
product Python files (net +227). These are Git diff diagnostics, not
complexity scores or a reason to reject functionality by line count.

The original audit was substantially addressed: existing Operand,
Application, Lineage, SourceOperationIR, field-owned scalar units,
normalization and the result ledger are real improvements. The principal
remaining issue is **operation eligibility and result demand still being
reconstructed from concrete producer types at several boundaries**.
Another group of optional CAD parameters does not close that issue.
Do not start a parallel OO hierarchy, universal geometry class, second
ledger, global registry or wholesale rewrite.

## Reconciliation of original audit

| Original finding | Observed current disposition |
| --- | --- |
| A1/A2 applied operations and lineage | Shared Operand, Application and Lineage exist; preserve. Residual specialized source eligibility and continuation restrictions below. |
| A3 operation planning | Focused pattern, transform, Boolean and modifier translators exist. Central planner still owns repeated producer-specific eligibility, and some material keys are asymmetric. |
| A4 execution/effects | BodyExecution and results.py are separate. S175 shares observed effects. Keep distinct partition/fixed participant checks. Further work needs a concrete remaining duplicated rule, not fewer branches by decree. |
| A5 datum/reference | Shared authored-origin and scalar coordinates exist. Some transform/reference and datum-history type lists remain. Do not equate origin with actual surviving face. |
| A6 unit roles | Field metadata and generic traversal are implemented in parameter_units.py; no geometry-type dispatcher in collector. Retain. |
| A7 paths/sketch | Path elements use _normalize_from; contour batching and observed curve binding remain. Pattern cardinality/spacing semantics still need cross-domain ownership review. |
| A8 feature specifications | PlasticSpec kind and fail-closed adapter mapping exist. No need to add more Hole/Boss variants as architecture proof. |
| A9 component and root ownership | Shared owner scope and placement helpers exist. Component/Occurrence facade and pattern entry differ; separate definition/placement identities remain correct. |

## Confirmed findings and proposed priority

### R1 — High: history-specific restrictions are repeated in three layers

- frontend/bodies/shape.py:1289–1313: _require_scalar_result has
  allow_scale and allow_retained_move flags; many unrelated operations
  call it. It rejects by producer history rather than the demand of the
  consuming operation. See also move at 252–285.
- ir/component.py:607–723: material_ownership repeats scale_allowed /
  split_allowed while accounting for exclusivity and owner identity.
- backend/solidcraft/translators/shape.py:239–378: scale_history and
  retained_history sets, concrete command whitelists and separate
  dependency checks repeat the continuation policy; result roles and
  actual operation demands are consulted only in parts of this path.
- ir/shape.py:2176–2188: two history helpers walk concrete transform
  types; ordinary Lineage already provides receiver and continuity.

This was explicitly left bounded at the S175 exit; it is not evidence that
S173–S175 failed. But the latest maintainer priority makes the residual
architecture debt relevant now, rather than waiting for more feature
requests. Neutral ownership and ambiguity checks are necessary at direct
IR boundaries; a backend-specific qualified-scope restriction should
not also become the neutral definition of a scalar result.

Proposed correction: trace existing allowed and refused operations through
one producer-result/consumer-demand vocabulary using existing Lineage and
ResultKey. Separate invariant, qualified-scope and measured backend limits.
Preserve existing error behavior and atomicity while removing repeated
history policy where the owning layer already knows it. Do not merely
rename flags into a capability table or permit arbitrary combinations.
Use ordinary and selected-side Move, Scale as a transform, and an
already supported complete-set repeat as witnesses. If a minimal existing
composition is needed to demonstrate reuse, select it deliberately and
review its public scope before adding behavior.

### R2 — High: exact material result keys are not symmetric

- backend/solidcraft/translators/plan.py:52–181:
  PlannedCommand.target is ResultKey; tool and fixed_targets are int-only.
  target_demand/result_role derive semantics from specific command types.
  bind() uses a list for scalar inputs and rejects ResultRef; executor uses
  the ledger instead. Determine actual remaining callers before removing
  or delegating this binding path.
- backend/core/execution.py:49–92: operand and operands already resolve
  ResultKey, but fixed_operands explicitly refuses non-integer keys.
- backend/solidcraft/executors/solid.py:109–145 uses these existing
  three demand routes with concrete command checks.
- ir/component.py:725–756 binds serialized role payload only for
  SplitSideIR and BodyMoveIR.

The asymmetry is real; it is not permission to accept role-valued tools
or dynamic participants without proof. Review whether existing target/tool
and fixed-participant binding can use one exact result reference contract
while keeping current eligibility and fixed membership checks.
Do not replace a selected role with its producer index or a first body.
Use ledger-only and scripted tests first. Role-valued Boolean operands
need a concrete approved witness and actual saved-edit behavior.

### R3 — High: Component and Occurrence are not one consistent placement facade

- frontend/components/component.py:333–441 and 561–677:
  copy, child, datum, attach, align, on, move, rotate and at have nearly
  identical method bodies/arguments, forwarding to shared helpers.
  The two rotate implementations both call rotation_arguments and _place.
  Component.feature and Occurrence.feature intentionally resolve a
  definition differently; definition configuration is not placement.
- Component.linear_pattern at 443–491 exists; Occurrence has no corresponding
  method. OccurrencePatternIR (ir/component.py:177–211) already accepts
  either ComponentIR or OccurrenceIR; the neutral test
  test_neutral_pattern_can_reference_exact_linked_occurrence proves it.
- backend/solidcraft/executors/assembly.py:363–388 rejects any source
  other than ComponentIR, nested owner, multiple patterns, joints and
  other actions. frontend/authoring.py:139–149 and Component's method
  also impose root/terminal constraints.

**Important distinction:** #1033 proves that later linked/nested exact
occurrence paths create free copies without a managed editable pattern
(run 49266789647); choosing the definition name instead is not equivalent.
Thus lack of editable linked pattern is a real upstream limitation;
do not silently add an Occurrence.linear_pattern that fakes it.
The duplicate *existing* placement methods are an independent code
quality issue. Share the existing facade behavior with a small internal
common placement contract or helper, preserving return type, identity,
mutability, and all signatures. The root occurrence pattern source
restriction must be explicitly classified as adapter capability, not a
reason to maintain duplicate unrelated placement behavior. The single
pattern / unrelated action restrictions are current qualified scope;
the cited #1033 result does not prove all are upstream limitations.

### R4 — Medium-high: pattern distance semantics split by object category

- accepted ir/shape.py:1338–1419, ir/sketch_pattern.py:43–100 and
  ir/component.py:185–199 each validate count/spacing/cardinality.
  Shape and Sketch already share linear_pitch for S176, but occurrence
  count and positive pitch use a separate validator and result quantity.
- accepted SolidCraft translators/patterns.py and sketch_pattern.py
  emit first-axis count/pitch/extent separately; OccurrencePatternCommand
  in commands/pattern.py emits count1/spacing1 on the same SolidCraft
  rectangular command. Material, sketch and occurrence identity binding
  correctly differ and should not be unified.
- S177 candidate shares a row and lowering helper for Shape/Sketch,
  but places the shared neutral distance logic under sketch_pattern.py
  and leaves OccurrencePatternIR/command untouched. The extra modes
  introduce optional count/list/extent fields and new grid resolution.
  This is a functional feature delta with some useful reuse, not a
  completed architecture correction across the three object categories.

Proposed architecture scope: use a single neutral distance/quantity
contract for the *already supported* count and scalar spacing across
Shape, Sketch, and root Component pattern. Preserve original-inclusive
count, signed sketch legacy spacing, quantity bounds, and owner-specific
results. Do not force occurrence support for additional modes. Add
cross-domain parameterized tests for accepted count one, valid quantities,
invalid values, units and wire preservation. A neutral helper should
not depend on a particular sketch or material producer. Later add
distance options only when scheduled for functional reasons. S177 is
approved but currently unqualified; recommend retaining its branch and
reconsidering integration priority, not deleting or unilaterally
reverting accepted S176.

### R5 — Medium: central planning and geometry lists remain extension hotspots

- ir/shape.py:456–511 enumerates composite geometry types for Move;
  _has_extrusion_datum and _extrusion_datum (2226 onward) traverse the
  same specific transform types for different questions. SourceOperationIR
  already provides origin and lineage. Do not introduce generic topology
  promises or force every analytical datum to exist.
- backend/solidcraft/translators/shape.py remains a 1500-line coordinator;
  plan_pattern (translators/patterns.py) and plan_transform
  (translators/transforms.py) contain different source-family eligibility
  rules for repeat and mirror. Existing exact feature span resolution is
  shared. Some restrictions reflect real SolidCraft behavior; classify
  before moving them. Avoid expanding the same type list in every
  operation, and avoid moving an entire dispatcher into subclasses
  simply to reduce its length.
- tests/static/test_architecture.py enforces layer/import boundaries
  and dependency direction, not behavioral substitutability. Use the
  existing static/unit owners to assert shared operation invariants.
  No separate CI architecture pipeline or ban on isinstance.

Review R5 after R1–R4 as concrete duplicated rules become visible.
Keep the successful P1/P2 and S173–S175 shared paths. Do not restart
datum, feature or backend architecture without a demonstrated defect.

## Proposed roadmap decision

| Priority | Candidate work (not numbered or approved) | Category | Exit criterion |
| --- | --- | --- | --- |
| 1 | R1/R2: shared result and consumer-demand policy | Architecture correction | Existing equivalent and invalid uses follow one semantic contract; exact keys, ownership, no duplicate continuation rule, same accepted tests |
| 2 | R3: existing placement facade consistency | Architecture correction | Existing Component and Occurrence operations share actual implementation and preserve identity/return behavior; qualified unsupported patterns remain explicit |
| 3 | R4: common existing pattern-distance semantics | Architecture correction | Same initial scalar quantity and unit semantics across all three domains; domain-specific result binding unchanged |
| 4 | R5: remaining concrete duplicate planner/reference rules | Conditional architecture correction | Each change removes demonstrated duplication or asymmetry; no generic framework |
| Later | S177 remaining distance variants, two-axis modes, extrusion options, additional Scale/Split variants, CNC relief, stacked bridges | Functional coverage | Schedule when necessary or prioritized by maintainer; preserve research |

Do not allocate all rows as new steps in advance. First decide whether
to finish or park the unqualified S177 candidate. Then select one bounded
correction in existing #947. Retain P3 archive and closeout as historical
evidence. This audit is a roadmap input, not a third architecture program.

## Acceptance and reporting

For each correction, name the concrete duplicated rule or inconsistent
existing operation; show existing versus proposed call path and owner.
Explain why it must be done now, whether the change is internal or public,
and what is explicitly deferred. Prove common behavior with existing
Shape/Component/Occurrence/Sketch cases where equivalent; preserve
distinctions between material, definition, placement, and observed curve.
Test unchanged public examples, negative ownership cases, exact original
geometry/parameter expressions, and representative saved replay where
behavior changes. Use existing acceptance and owner merge gates.
Report which branches/condition lists were removed or justified, not
only the number of new passing tests. Stop when concrete findings are
resolved or bounded with evidence.

S177 current qualification: 49575754759 failed selection; 49577048202
failed formatting in three files before product test execution. Neither
proves an architecture defect or acceptance. No additional candidate
implementation or correction performed during this audit.
