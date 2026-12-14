# Change 0429 — Ordinary symbolically moved cylinder pattern tool (S161)

Refs #483, #1018. S160 permanent primary, Extended and exact archive
are verified. Maintainer continuation at 2026-12-13 18:54 UTC after the
concrete S161 proposal is interpreted as approval of its bounded scope.

## Intent

```python
plate = Box(length_mm, 30, 5, anchor=Anchor.BOTTOM)
seed = Cylinder(d=6, h=height_mm, anchor=Anchor.BOTTOM).move(
    x=-length_mm / 2 + inset_mm, y=-pitch_y_mm / 2, z=3,
)
tools = seed.rectangular_pattern(
    count=(nx_count, ny_count), spacing=(pitch_x_mm, pitch_y_mm),
)
model = plate + tools  # or plate - tools for cutting
```

Extend ordinary rectangular pattern Boolean operands to a single
exclusive relative move chain ending in a cylinder. Default XY, start
alignment, no reversal or omission, connected join or single remaining
cut solid. Retain the exact authored pattern and Boolean, position
expressions, dimensions, anchor and signed axis, including count one.
No new signature, neutral IR, runtime, production SCPF changes or
consumer migration. Pinned SCPF bd9f4a4749c72be115eec78637ebf75667770cb1
supports direct moved primitive CSG and feature patterns but does not
establish this ordinary patterned operand contract. Preserve existing
ordinary literal and attached tools, explicit patterns, independent
body patterns, and prior refusal of independent/shared/annotated tools,
arbitrary transforms, named or selected composite operations, and
unsupported result sets. Non-default grids remain separate.

## Ordered work and acceptance

1. Extract the existing structural moved-cylinder chain recognition
   from the applied-join eligibility policy, preserving its selection
   restrictions. Audit all consumed members plus the ordinary pattern
   wrapper before execution, across material paths and owner boundaries.
2. Share existing symbolic center composition with the ordinary tool
   planner. Emit one receiver-bound cylinder join/cut and its exact
   observed feature pattern. No temporary tools, Combine, synthesized
   authored operation or parameter evaluation.
3. Test exact plan, unchanged serialization, count-one retention,
   signed axes, multiple moves, exclusive identity, copied and
   nonmaterial references, equal independent tools, linked occurrences,
   refusals for unsupported modes and selected composite operations.
   Replace only the obsolete refusal of the newly approved valid case
   with positive coverage; retain all other existing assertions.
4. Measure neutral and public ordinary join/cut geometry, both signed
   Z axes, count/pitch/size/position edits, overlapping stations and
   an outside original cut. Verify exact feature identity and saved
   reopening; retain explicit applied and independent pattern controls.
5. Update specifications, verification, API, CHANGELOG and current plan.
   Cheap source feedback, focused measured tests, full Ready, owner
   integration, permanent primary and immutable archive.

Research #1018 run 49149461271 passed 18 cases: current ordinary
join/cut refusal, existing independent and explicit cut controls,
direct symbolic cut and overlap/outside-original cut, S160 horizontal
axis anchors, and direct non-default alignment/reversal. The last
cases do not authorize a non-default grid extension.

## Candidate feedback

Source 49150712700 passed 1850 unit, 479 integration, seven architecture
and the API checks (34.6 s). Earlier lint, formatter and architecture
failures were corrected: the existing shape planner owns eligibility and
passes the chain to the Boolean translator. The architecture dependency
assertions and all existing geometry tolerances are unchanged. Focused
SolidCraft 49150845168 passed 11/11 neutral and public cases (61.1 s),
including both signed Z axes, overlap, outside original cut, and all
three public Boolean operators. Add a separate ordinary-spacer BusPrint
case using the unchanged S160 geometric oracle and original witness.
Full Ready and permanent evidence remain pending.

Focused 49151073086 passed 14/14 cases in 56.4 s, including the new
ordinary-spacer BusPrint case and the two earlier public S160 witnesses.
The original catalog geometry, six bores and appearance are retained
at PCB lengths 64 and 68 mm through saved reopening. The catalog source
itself is unchanged. The candidate is ready for the complete acceptance
run; no acceptance claim before that and permanent publication.

## Accepted result

Full Ready 49151328672 passed in 246.3 s; owner-merged #1020 to DEV
106652d11883b132d99e9063027d40291dba501d. Permanent primary
49151924837 passed in 335.2 s, publishing evidence
dc517cdc7edb6e5b86020bd50ba5235c0d1f7fd3. Archive tag
snapshot/step0161 at 4c3f37f4075fdd241a2285955d31d63e252ea568
has the exact accepted tree f71ad0d907d4721b4507b45a3df5dd8ad37e86d6.
See the [S161 review](../history/reviews/step0161-symbolic-pattern-tool.md).
