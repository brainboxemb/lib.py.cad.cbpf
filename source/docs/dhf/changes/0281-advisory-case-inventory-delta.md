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

## Current-lane reader compatibility (I004/I001 refresh)

Status: residual candidate preparation, 2026-12-08, DEV dded55b9.
Ten of the fifteen #616 payload paths are already byte-identical in DEV;
the older worker weights and Pages fixture changes are superseded by later
accepted implementations. Transfer only the original advisory case-delta
implementation, its regression tests and this record. Do not copy the
stale aggregate or change mandatory verification gates.

The current build lane can contain validated I004 adoption evidence. The
existing comparator rejects it because the preserved manifest names the
issue execution branch and merge-tree SHA. Retain the original execution
identity checks, then resolve applicability with the existing common
adopted_qualification reader when adoption.json exists. Require the exact
accepted DEV SHA for a permanent baseline, retain execution SHA and branch
in its summary, and reject incomplete, incompatible or tampered adoption
records. Do not treat raw Ready artifacts as accepted or add a new trust
authority. All original baseline constraints and advisory semantics remain.

Acceptance: preserve every pre-existing report key, execute the original
three case-delta regressions and explicit adopted baseline positive and
negative controls. Compare actual current-lane adopted evidence against a
pinned accepted baseline and clean candidate; verify unchanged TEST/VER
links and honest observation differences. No publication or product change.
Use independent module checks, then normal full qualification and governed
integration after the modeling and #621 integration boundaries. A mandatory
ratchet or new exception policy is explicitly out of scope.
