# Change 0449 — Shared Move, datum and applied feature rules (S180)

Refs #947, audit #1098 R5 and #1106 section 37. The inventory phase is
complete. This bounded implementation addresses the remaining three
concrete decision sites, without expanding modeling capability.
Base S179 merged DEV `0d7f720ce1418671b4924a380e41612ee7a07965` (#1103); its permanent qualification
and exact archive remain prerequisites to Ready and acceptance.

## Defect and shared owners

- ShapeIR.translated and direct BodyMoveIR authoring repeat the
  ordered-literal Move source family classification. The direct symbolic
  path also misses the terminal joint-result refusal. In ir/shape.py,
  share the existing ordered source classification and the Split/joint
  source check. Keep literal primitive/attachment/alignment placement,
  symbolic offsets, selected Split-side identity, no-op behavior and
  ordinary domain diagnostics. Reject terminal joint results at both
  authoring paths, rather than allowing a symbolic Move to reach the
  backend. Do not admit additional continuation families.
- _has_extrusion_datum and _extrusion_datum repeat the exact Move,
  Rename and Rotate history classification. Share that classification
  within the existing reference owner; retain actual origin and basis
  evaluation, supported join matching, symbolic angular refusal and
  distinct primitive/loft handling. No general topology or reference
  hierarchy.
- Pattern and feature Mirror planning repeat the bound-target/no-tool
  rule for exact applied spans. Share the check in translators/plan.py
  next to resolve_feature_spans. Keep exact source-family decisions and
  the two separately validated consuming exceptions (drafted join
  pattern and drafted cut-row mirror). Do not alter legacy named spans,
  material effects, exact result keys or command fields.

## Ordered implementation and exit evidence

1. Share the neutral Move and datum rules; test literal versus ordered
   authoring, symbolic expression identity, retained and terminal Split
   and joint behavior, independently expected rigid datum coordinates and
   unsupported histories.
2. Share the planner's applied target check; test missing target,
   detached tool and exact consuming exception without substituting a
   different result. Preserve all existing applied-pattern and mirror
   assertions, including the drafted consuming cases.
3. Review the actual diff against the three findings; qualify source
   and existing backend cases with current gates. Reconcile the exact
   S179 archive before Ready, full qualification and controlled DEV
   integration. Perform one final verification of the known R1–R5
   obligations; do not restart the audit inventory.

No public signature, additional modeling mode, runtime version,
architecture framework or qualification gate change.
