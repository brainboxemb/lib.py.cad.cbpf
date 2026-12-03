# Change 0100 — exact face provenance, focused consumer priorities

Maintainer clarification 2026-12-03: native Pipe has no identified current
consumer requirement, while Revolve and Loft are important. Tube, RectTube,
OvalTube are compositions of existing primitives and Shell. A new consumer
blocker #317 exposes incomplete named edge selection. Reserve S75 immediately
after S74 for this repair; S76 Sketch Transformations, S77 Tube, S78 Revolve,
S79 Loft, S80 HUB75 qualification, S81 Sweep. Defer Native Pipe without a step.
Placing HUB75 ahead of Sweep is a scheduling decision to avoid an unproven dependency.

## Bounded repair #317

Use the approved Edges.between("side_bevel", "inner_horizontal") and
Edges.between("side_bevel", "inner_vertical") vocabulary. Classify operands
from the actual receiver history and exact profile segment/operation names.
Preserve existing profile/profile shared-vertex rail semantics and unique
cardinal selector ambiguity behavior. Match actual current shared edges
between verified face provenance sets; reject missing, stale, colliding,
unrelated or ambiguous provenance. Never use global largest-face selection,
coordinate picks or repair solids as a fallback. Reuse existing named edge
and operation-face observations; investigate a shared exact provenance
representation only where required by these contracts, not a new general
topology framework. Probe #318 already examines all three actual CornerBracket
inner-corner variants; use its evidence rather than duplicate the probe.
Review generated/generated junctions only if the real consumer requires them.
Acceptance is the real no-wedge CornerBracket native fillet/chamfer sequence,
independent dimensions, sharp/fillet/chamfer variants, saved edits and
existing selector regression tests. Record legitimate geometry differences
from historical workaround STEP. Do not relax tolerances or modify accepted
snapshots. Related #273/#294/#302 stay linked, not automatically in scope.

## Iteration discipline

The S74 consumer exposed a production-contract mirror ownership regression;
its independent MFT expected volume also double-counted overlapping cuts.
Separate confirmed implementation errors, unsupported contracts and flawed
test expectations. No broad architecture rewrite by default. For local
changes use existing focused collections when supported; run cheap checks
before native CAD and keep full qualification for shared code and final
acceptance. Measure actual elapsed times and failure causes in #201.
Complete the Tube candidate using its existing factory implementation;
no new backend/IR primitive. Keep full consumer proof and exact-head gates.
