# Change 0442 — Material result planning consolidation (S173 candidate)

Refs #947/#948, maintainer architecture-first direction 2026-12-15,
integrated plan #1085. S172 accepted source fea0ca6d, permanent
49526114308, archive d70d8830 and final review #1086.
This is the next internal P3 milestone, not an additional architecture
program or a new Scale/Split feature.

## Objective and impact

Make the existing owner-local ResultKey the receiver identity of a
planned material operation. Remove the parallel Split-side Move lowering.
The public API, neutral IR/serialization, ownership rules, parameter
semantics, backend command wire schema and accepted capability boundaries
remain unchanged. No source migration, runtime or production Forge change.
Pinned production SCPF 0baee90c has no Split/Scale API; this internal
change neither adds nor removes production parity.

The current path for ordinary BodyMoveIR is plan_transform -> command
index -> BodyExecution. S172 instead walks the Split/Move chain through
_realize_split_side, duplicates offset lowering and packs the same
reference into target + target_role, then reconstructs ResultRef in the
executor. Consolidate these paths as follows:

- PlannedCommand.target carries ResultKey (int or ResultRef). A producer
  index is only a projection for command metadata, not a material
  operand. Existing int-only feature/projection/history consumers must
  remain explicit and reject or stop at a role boundary, not silently
  treat it as an aggregate. Tools and fixed targets retain their current
  integer contract because no role-valued tool is qualified.
- The owner-local planning state retains the exact shared partition
  producer once; material resolution handles a SplitSideIR reference,
  all operations use their existing lowering. Normal and role-selected
  BodyMoveIR use plan_transform and the same offset/command construction.
  Preserve the existing owner-local placement and Box scope; distinguish
  the required managed Move validation from the material reference.
- Executor resolves the planned key directly through BodyExecution.
  Retain exact command effects, both-role accounting, stale/duplicate
  rejection, command and feature identity and unchanged runtime schema.
- Preserve the existing frontend/IR guards and exact serial form in
  this bounded change. The remaining P3 obligations in the active plan
  follow after acceptance; do not broaden Scale, Split, Boolean or
  Pattern behavior while migrating result keys.

## Ordered implementation and acceptance

1. Record this change before code. Migrate the internal receiver
   representation, normal Move lowering and role resolver together.
   Review the affected plan indexing, feature history, copy, sheet and
   presentation consumers. No new runtime registry or speculative manager.
2. Update the existing role-plan tests to assert exact ResultRef operands,
   not decomposed fields. Prove ordinary and role-selected symbolic and
   literal Move have the same lowering and identical command payload
   semantics; one producer, both role orders, untouched sibling, repeated
   Move and distinct equal producers. Keep existing refusal and ledger
   assertions, verify legacy scalar binding refuses a role key.
3. Run focused static/unit/source checks first, then the existing measured
   Split/Move replay and complete exact-head Ready qualification. Preserve
   existing assertions for all other capabilities; no qualification
   selection change for Ready.
4. Before Ready, inspect the actual diff: removed duplicate Move lowering
   and separate target_role representation, retained backend-specific
   validation, before/after code size and remaining P3 obligations. Full
   owner-controlled DEV integration, permanent qualification, exact
   archive and retrospective. Do not start a dependent step before
   acceptance.

Success is simpler shared code, not a new supported operation combination.
