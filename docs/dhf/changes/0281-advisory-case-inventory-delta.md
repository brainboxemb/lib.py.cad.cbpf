# Change 0281 — Advisory verification case inventory delta

Refs #374 (T07), existing Change 0132. Baseline S117 dev 230e0135,
permanent run 47827977257. #616 consolidation is independently qualified;
this change does not overlap its files or change a modeling milestone.

## Design impact

Existing advisory delta detects a removed TEST or VER mapping and a VER
without any passing case, but a parameterized TEST can lose one of several
passing cases while retaining its ID, link and at least one passing result.
Report that difference without inferring adequacy or enforcing a gate.

Extend the existing report additively: distinguish changed verification
criteria/method/targets from changes solely to ownership; for TEST IDs
present in both revisions, report exact added/removed observed node IDs,
changed status on retained nodes and before/after passing-case counts.
Node paths are observation identities, not semantic TEST identities;
a reviewed path move must not be reported as a removed TEST or link.
Use the existing full-primary flags to distinguish complete evidence from
focused or older comparisons. Do not invent a persistent mapping or
exception format. No new required metadata, test selection, gate, runtime,
production source, or archived snapshot change.

## Ordered work and acceptance

1. Preserve all existing report keys and behavior; add deterministic review
   hints only. Continue using the same evidence loader and stable IDs.
2. Add small independent regression cases for lost parameterized passing
   case with preserved link, changed outcomes, reviewed path changes,
   owner-only versus criteria changes and identical observations.
3. Run focused verification module tests and compare retained exact S116,
   S117 and #616 evidence; report observed changes and known limitations.
4. Submit for compatible milestone integration only after independent module
   and normal exact-head qualification. Do not merge on frozen S117.
   Any mandatory incremental gate or ID-specific exception schema remains
   subject to separate explicit maintainer review under Change 0132.
