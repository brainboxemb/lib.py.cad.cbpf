# Change 0430 — Ordinary cylinder pattern grid placement (S162)

Refs #483, #1022. S161 permanent primary and exact archive verified.
Maintainer continuation at 2026-12-13 19:26 UTC after the concrete S162
proposal is interpreted as approval of that bounded scope.

## Intent

```python
from cbpf import Axis, Box, Cylinder, Plane

plate = Box(100, 6, 80)
seed = Cylinder(d=4, h=4, axis=Axis.Y).move(y=3)
tools = seed.rectangular_pattern(
    count=(4, 3), spacing=(15, 12), plane=Plane.XZ,
    alignment=("center", "end"), reversed=(True, False),
)
model = plate + tools
```

Extend ordinary rectangular cylinder pattern operands of join/cut to
start, center and end alignment and per-axis reversal. For a relative
move chain allow the three existing principal-plane direction pairs.
Preserve existing literal direction eligibility. Original remains at
its authored position, including count one and even centered counts.
No new signature, neutral representation or command mapping. Pinned
production SCPF bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish
ordinary pattern consumption; no production changes or consumer migration.
Do not broaden attached extrusion patterns, explicit moved-cylinder
selection, suppression, arbitrary transforms, multi-body consumption,
shared/annotated tools or selecting a composite Boolean as one feature.

## Ordered work and acceptance

1. Reuse the existing ordinary tool eligibility and emit_pattern mapping;
   restrict only attached extrusions to their previous alignment and
   reversal policy. Recognize positive principal-plane pairs for moved
   cylinders without altering applied-source policy.
2. Test exact plan, unchanged authored serialization, count-one retention,
   mixed alignment/reversal, literal and moved seeds, XY/XZ/YZ directions.
   Replace only obsolete refusals; preserve other-grid, ownership and
   composite refusals and explicitly test unchanged attached limits.
3. Measure neutral and public ordinary join/cut geometry with mixed
   center/end and reversal, independent station offsets including odd,
   even and one counts, pitch, position, stock and size edits and reopen.
   Verify observed feature identity, single receiver and no temporary
   tool or Combine.
4. Update specifications, verification, API, CHANGELOG and current plan.
   Source checks, focused measured tests, full Ready, owner integration,
   permanent primary and exact immutable archive.

Direct command research #1022 run 49152545786 passed eight cases including
four combined XZ/YZ alignment/reversal cases. Prior XY non-default
research #1018 and literal research #1011 also passed. No public extension
is established by those probes alone.
