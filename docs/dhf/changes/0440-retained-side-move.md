# Change 0440 — Relative Move after oriented retention (S171)

Refs #947/#948/#1044. S170 permanent 49503180832, Extended
49504800865 and exact archive 70d06091 verified. Continue the approved
Split composition target within the measured retained-side envelope.
Research #1074, run 49502570293, proves both retained sides followed
by managed relative Move, including parameter edits and invalid-plane
recovery. Shared-definition extension must be verified independently.

## Objective and public API

```python
from cbpf import Box, Keep, Parameter, Plane

distance = Parameter("move_mm", 15, unit="mm")
model = Box(20, 8, 6).split(Plane.YZ, keep=Keep.POSITIVE).move(y=distance)
```

No new public signatures. An exclusive retained half-space may be
translated by literal or symbolic XYZ displacements in its material
owner, including repeated ordered moves. A zero move does not emit a
feature. Keep.BOTH remains terminal, and only the existing bounded
Box/relative Move source family qualifies. Other geometry, references,
annotation, copy, absolute placement, rotation, Scale and configuration
remain unsupported. A component definition is constructed before its
occurrence placement; qualify this scope separately. No independent
positive/negative selectors yet. Existing models remain unchanged.

## Architecture and implementation order

1. Recognize Split reached through relative Move without changing the
   neutral partition boundary. Keep exact source identity and existing
   BodyMoveIR serialization; do not invent a scalar origin or a new type.
   Require current owned roots and retain transitive scalar-use guards.
2. In SolidCraft planning lower the retained Move before asking for a
   scalar center. Recognize ordered Move continuation in the command
   plan, preserving terminal complete partitions, exclusive authored
   dependency use and other consumer refusals. Reuse the validated
   Split/Remove result and existing MoveCommand and BodyExecution
   ownership transfer. No new body registry.
3. Verify authoring/refusals, direct IR, neutral file/memory source,
   exact command plan, other-adapter refusal and independent measured
   replay. Check both orientations, literal and parameter moves,
   repeated moves, invalid-plane recovery, saved reopening, independent
   witness and exact feature identity. Include local definitions and
   shared occurrences only when verified.
4. Full current-head Ready, owner-controlled DEV merge, permanent
   qualification and immutable archive. No dependent numbered
   implementation before that boundary.

## Compatibility

Production SCPF at 0baee90c has no Split contract. This is an additive
CBPF extension of existing method composition, not a change to
production Forge. No runtime, other backend or consumer migration.
No claim of general partition member identity or concave retention.

## Candidate checkpoint

Independent shared-definition retained Move research #1074, exact
head fa4449e2, run 49507349512 passed all twelve cases, including both
new definition-local Move cases, the original no-Move controls and
independent world bounds through saved edits. The initial false-mode
failure was a test variable collision; correct the variable without
changing the oracle. The stale-base synchronization and format failure
are recorded separately. Candidate review identified the neutral owner
validator's root-only partition restriction. Permit only a final
contiguous relative Move chain for explicit retention, while preserving
exclusive paths and the occurrence datum refusal. The first candidate
run 49507957582 stopped on an unused test variable; no measured product
qualification is claimed yet.
