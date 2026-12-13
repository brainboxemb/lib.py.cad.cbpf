# Change 0426 — Ordinary patterned cylinder as a Boolean tool (S158)

Refs #483, #995, #948, #1011; S157 accepted and archived.
Maintainer's 2026-12-13 09:18 UTC continuation after the concrete
S158 proposal is interpreted as approval of this bounded change.
Public behavior extension; no signature, neutral IR, serialization,
runtime or production SCPF changes. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish this
ordinary pattern tool contract.

## Intent

```python
from cbpf import Anchor, Box, Cylinder

plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
seed = Cylinder(d=4, h=8, anchor=Anchor.BOTTOM).move(x=-20, y=-5, z=4)
posts = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
model = plate + posts
```

Subtraction uses the same ordinary pattern operand; the seed for
the blind pocket example starts at Z3 with height 5. Preserve
the authored pattern and Boolean dependency and immutable operands.
Existing models need no migration.

First scope is a direct unshared unnamed unannotated CylinderIR
seed, ordinary unshifted rectangular BodyPatternIR, original-inclusive
count, start/start alignment, false/false reversal and no omission,
right operand of join or cut on one material receiver. Keep editable direct primitive dimensions and pattern expressions;
initial seed placement is literal. Symbolic move is a distinct BodyMoveIR
source and is outside this direct CylinderIR checkpoint.
Count one retains an editable repeat. Overlapping cylinders and an
unchanged original cut are permitted where SolidCraft supports the
material operation. Connected-solid join and single remaining cut
receiver only; disconnected, split and empty material results not
established. Do not infer connectivity from a body name. Preserve
SolidCraft diagnostics; no geometry classifier or blanket warning
rejection.

Other tool families, attached extrusion, nested patterns, arbitrary
body-set consumption, intersection, independent use of the same
seed or tool set, other pattern modes, omission/reversal/alignment,
and separate feature selection/naming/suppression of the composite
Boolean are outside this first scope. Preserve existing independent
terminal patterns and explicit applied pattern behavior.

## Design and ordered work

1. Before lowering, audit exact authored tool and seed identities
   across material roots and separate component definitions. Count
   material paths with saturation at two; record incoming references
   separately to catch nonmaterial uses. Do not count linked occurrence
   references as additional material construction paths. The audit
   is local to preflight and candidate-specific. Preserve all unrelated
   immutable operand reuse and existing copy checks.
2. In plan_boolean recognize only the bounded ordinary tool. Emit
   one receiver-bound CylinderCommand with actual feature observation
   requested, followed by existing pattern command emission with
   its exact seed index. No synthetic authored geometry, fixed tool
   names, additional body creation, new result registry or fallback.
   Reuse existing response and ledger validation. Retain the terminal
   result guard elsewhere. Refuse demands for the composite Boolean
   as a single named/selected/suppressed feature.
3. Prove plan and refusal cases including shared ancestor, shared
   roots/components, equal-but-distinct seeds, nonmaterial references,
   independent body patterns, subsequent cuts and exact parameter
   binding. Measure join/cut using neutral IR, including count one,
   growth/shrink, pitch/height edits, overlapping stations and original
   cut outside. Verify public ordinary syntax and component ownership
   with independent volume and section oracles. Reopen after edits.
4. Update specifications, verification, API and CHANGELOG. Complete
   full Ready, owner integration, permanent primary and archive.

Existing #995 measured static Combine leaving an extra tool on count
growth, and existing applied route passing count, pitch, height and
reopen. #1011 runs 49090012683 and 49090194297 prove overlap and
outside-original cut for the measured collinear cases. These are
engine feasibility, not proof of the new authored lowering.
S157 exact snapshot 7cde17ec, permanent 49089796261 and Extended
49090308617 passed. Attached annular extrusion remains a separate
checkpoint, not part of this implementation.

## First geometry feedback

49092469261 failed before CAD execution: the new test attempted to put a
ParameterIR directly into ShapeIR.position. The existing neutral contract
requires finite numeric coordinates; a symbolic public move creates a
BodyMoveIR instead. That source is not the direct CylinderIR subset.
Use the actual supported literal placement and independently edit diameter
and height, both grid counts and pitches. Retain the same analytic volume,
section, identity and save/reopen assertions. Add a refusal for symbolic
moved seed and document the limitation explicitly; do not broaden neutral
placement or silently freeze the expression. Track the symbolic placement
case as a separate capability under #483/#475.
