# Change 0410 — S144 multi-command feature groups

Status: implementation candidate on a separate branch. Baseline S143 DEV `e954c092c76a773eaeb53037d6fe99e57e34972b`. Product implementation began after permanent run 48971424922, Extended 48971943231 and identical-tree S143 snapshot 2d84cfaa were verified.

## Existing and desired behavior

A selected unnamed union of placed cylinder/cone cutters already lowers
to an ordered series of applied cuts for the existing rectangular
pattern case. Grouped patterns and feature mirrors currently reject
logical sources that realize more than one command. Additive joins are
also restricted to the immediate supported rectangular cases.

Extend the existing exact feature-span contract rather than introduce
another selector, registry or per-consumer implementation.

```python
from cbpf import Box, Cylinder, Plane

plate = Box(120, 100, 10)
a = Cylinder(d=6, h=20).move(x=15, y=15)
b = Cylinder(d=4, h=20).move(x=25, y=15)
tool = a + b
cut = plate - tool
finished = cut.chamfer(0.5, edges=[(18, 15, 5)])
model = finished.mirror(Plane.YZ, source=[tool, finished])
```

Desired one closed plate; bores at (±15,15) with radius 3 and
(±25,15) with radius 2. Only the radius-3 upper rims have 0.5 mm
chamfers. Independent removed volume =
`2*pi*(3**2+2**2)*10 + 2*pi*0.5**2*(3+0.5/3)` mm³.
The fixed pick isolates composition; general slot-rim references are
separate consumer acceptance.

## IR and backend contract

The neutral selection retains two logical operations (cut, chamfer) and
`operation_refs: [1, 0]`; the cut's existing recorded span contains two
ordered feature-producing commands. Mirror or pattern binds the complete
three-command span in receiver timeline order, with distinct observed
feature identities. Do not expose a generated command span to the public
API, manufacture a temporary tool body or silently drop a member.

For direct additive joins followed by cuts and edge modifiers, determine
the engine-supported dependent groups using pinned 0.61.0 upstream
tests and one representative independent measured witness. Preserve
existing rectangular immediate additive behavior. Broader unsupported
geometry, cross-owner, separate body, and overlapping/ambiguous spans
remain explicit errors. No blanket promise for all SolidCraft operations.

## Bounded verification

1. Direct unit/plan: two logical sources -> three observed command indices;
   reverse selector order, aliases and foreign history, exact identity and
   no duplicate command membership. Existing single-command groups remain.
2. Controlled response: three distinct deliberately non-guessed feature
   names, no body recreation; invalid/missing span member fails before
   sending the repeat.
3. Measured CAD: composite cutter and modifier with feature mirror and
   supported patterns, plus one dependent join/cut/modifier group. Compare
   analytic volumes, exact positions and upper/lower rim topology, save,
   reopen and parameter edits. Preserve the existing standalone composed
   rectangular pattern and immediate join tests.
4. Unsupported families continue to fail explicitly. Keep the existing
   geometry tolerances and CI gates. No new framework.
5. Own Change, PR, DEV acceptance and immutable snapshot; S145 consumer
   validation is separate. If the additive contract needs broader changes,
   finish the independently useful multi-command subset first and allocate
   a separate step, rather than holding all of S144.

Production comparison: pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1
has public feature pattern selection; the proposed logical multi-command
span selection is a CBPF extension, not a production parity claim.
Existing signatures and wire formats remain unchanged. No model migration.

## Additional executable target examples

A dependent additive group can be authored with ordinary operations:

```python
from cbpf import Box, Cylinder, Plane

plate = Box(120, 100, 10)
boss = Cylinder(d=12, h=6).move(x=20, y=15, z=7)
raised = plate + boss
cutter = Cylinder(d=4, h=30).move(x=20, y=15)
drilled = raised - cutter
finished = drilled.chamfer(0.5, edges=[(22, 15, 10)])
model = finished.mirror(Plane.YZ, source=[boss, cutter, finished])
```

The two raised annuli are centered at (±20,15). The plate extends
from z=-5 to z=5, each boss reaches z=10 (five mm protrusion), and
each radius-2 bore extends through the complete 15 mm thickness.
Both upper bore rims have a 0.5 mm chamfer. The outside plate and
lower rims are unchanged. Independent volume:
`120000 + 2*pi*(36*5 - 4*15 - 0.5**2*(2+0.5/3))`.
This is a target, not a measured S143 result.

| Case | Expected logical/physical membership |
| --- | --- |
| Composite cut alone | one logical source; two observed cut commands |
| Composite cut + modifier, reversed source order | two logical sources; cut A, cut B, modifier |
| Composite cut group linear | original pair and one translated pair; only A upper rims modified |
| Composite cut group rectangular | exact grid of pairs; complete group repeated |
| Composite cut group circular | both cut centers rotated together, modifier on A |
| Composite cut group path | both cut centers translated along the authored path |
| Composite cut group mirror | centers above, one receiver |
| Additive join + cut + modifier rectangular | each complete raised annulus and drilled rim repeated in order |
| Additive join + cut + modifier mirror | two independent expected raised annuli on one plate |
| Duplicate alias in group | refuse before any new authored root |
| Overlapping physical span or foreign history | refuse before issuing the repeat |
| Saved dimensional edit | all members follow source dimensions; independent volume/topology |

The first implementation should reuse the existing composed-cut lowering
and `resolve_feature_spans`; remove only the group-width restriction
for spans already proven to be ordered target-bound operations. Avoid
extending arbitrary boolean/tool types. Confirm additive eligibility
separately instead of removing the immediate-join guard globally.

## Minimal test-first neutral witness

The first S144 backend unit case can be expressed without opening a CAD
session (same imports and translator as the existing applied-pattern tests):

```python
base = ShapeIR(BoxIR(120, 100, 10))
a = ShapeIR(CylinderIR(6, 20), position=(15, 15, 0))
b = ShapeIR(CylinderIR(4, 20), position=(25, 15, 0))
tool = ShapeIR(BooleanIR(a, b, "join"))
cut = ShapeIR(BooleanIR(base, tool, "cut"))
bevel = ShapeIR(
    EdgeModifierIR(
        cut, 0.5, Edges("points", points=((18, 15, 5),)),
        kind="chamfer",
    )
)
root = ShapeIR(FeatureMirrorIR(bevel, Plane.YZ, (1, 0)))
plan = ShapeTranslator().translate_shape(root)

assert len(plan) == 5
assert tuple(step.target for step in plan[1:]) == (0, 1, 2, 3)
assert all(step.tool is None for step in plan)
assert all(step.pattern_source for step in plan[1:4])
assert plan[4].command.feature_sources == (1, 2, 3)
```

The current S143 one-command-per-logical-group guard is expected to
reject this target. The test should fail before S144 implementation.
The existing multi-command cut lowering already provides indices (1,2);
the group must retain that span instead of substituting only its last
member. The same three source indices apply to each repeat mode where
the independently defined geometry is valid. These are explicit
expected indices, not values generated by the planner under test.

Initial additive scope: a direct cylinder join, with a later cut and all
intervening receiver operations explicitly selected, limited to rectangular
pattern and feature mirror. Other direct additive families and arbitrary
partial groups retain their earlier limits. The pinned upstream engine
patterns_tests.rs:3320,3344,3507 provide related join/cut evidence. No
new public selector or IR format is needed.

## Focused evidence

Run 48973693933 on 6da57576 passed 1,566 unit cases, 475 source
integration and all 27 selected CAD cases (seven new). All twelve
plan cases and four controlled reply cases passed. Measured cases
cover all four explicit grouped pattern modes and feature mirror,
and the complete cylinder join/cut/chamfer group in rectangular
pattern and feature mirror. Saved dimensional edits and reopen passed
with independent volumes, bore positions, cylinder areas and chamfer
locations; composite cutters also retain sharp lower rims.

First run rejected the unmapped test module; register it in the existing
primary inventory. The next stopped at formatting. Run 48973419951
passed all unit and source tests and three composite modes before its
path witness failed: SolidCraft starts at the projection of the source
onto the guide, not its first vertex (pinned upstream patterns_tests.rs
1755 onward). The original guide crossed the nearest vertical segment.
The corrected guide places both original source centers on a long
forward segment; independent expected stations remain +20 mm along X.
No measured tolerance or group membership assertion changed. The new
module uses the existing runtime, fixtures, and primary worker policy.
Full Ready and permanent evidence remain outstanding.
