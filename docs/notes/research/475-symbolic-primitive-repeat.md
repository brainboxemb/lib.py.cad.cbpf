# Symbolic primitive repeat — BusPrint witness (#475)

Research only, accepted S157 source and no changes to product,
neutral placement, catalog, active step or acceptance criteria.
S158 ordinary direct-cylinder tool implementation independent.

BusPrint #467/#470 uses symbolic mounting centers. Public
Shape.move(x=expression) produces BodyMoveIR rather than a literal
ShapeIR.position. The applied rectangular source eligibility only
recognizes direct CylinderIR or exact face extrusion. Before a
general primitive placement extension, prove the actual receiver-bound
SolidCraft commands can retain these coordinate expressions and
repeat exact observed feature identities.

Cylinder: plate length pcb_length+18, width 25, height 2, anchor
BOTTOM. Join Ø8, height 2, at (-pcb_length/2+4,-0.5,Z2);
repeat pitch pcb_length-8, count 2 along X. Expected volume
2*length*width + 2*pi*16*2. Check both post tops and surrounding
plate; independent PCB length and width edits and saved reopen.

Sphere: plate length 82, width 25, height 2. Radius 1 relief
center (length/2-6,width/2,-0.1). Repeat exact cut with count 2×2,
directions -X/-Y and pitches length-12,width. Four half-spherical
caps remove 4*pi*0.9^2*(1-0.9/3)/2. Measure bottom relief at
inboard distance 0.2 and adjacent intact floor. Verify independent
length/width edits and reopen. A failure is an engine limitation,
not permission to freeze coordinates or discard geometry.

Use the existing primitive translators' expression rendering and
the actual observed SolidCraft feature response, not an inferred
timeline name. Research does not establish a public source
eligibility change or exact full catalog assembly.

## Measured result (2026-12-13)

Focused SolidCraft run 49092818645, job 151012981533, at
1b2848958fb5044b7ee03c418ad2d81c5af3167e: both geometry cases passed
(2/2; 6.19 s test execution). Both retain one receiver, correct
feature identity, independent volume and surface stations through
length/width changes and save/reopen. Direct symbolic primitive
commands and subsequent feature repeat are therefore feasible for
these witnesses. Public symbolically moved primitive recognition
and lowering remain unimplemented; do not infer support for other
transforms, shared operands, or full catalog models from this probe.

## Proposed library design (review only)

The existing composed-cut traversal in `translators/booleans.py`
retains expressions via `add_scalar` while walking BodyMoveIR and
using `primitive_center_coordinates()` on the terminal primitive.
Consider extracting its single-primitive translation recognition
rather than creating a separate model representation or evaluating
coordinates. For the new scope, walk only unshared, unnamed,
unannotated BodyMoveIR nodes ending at CylinderIR or SphereIR;
retain all wrapper positions, move offsets, anchor and primitive
size terms in the center expression. Keep the exact authored outer
operand as the Boolean/feature selection identity. Reject rotations,
copies, mirrors, nested Boolean tools and separately consumed
geometry in this new path. Do not broaden ordinary unrelated
Boolean behavior accidentally. Prove the existing composed-cut
route is unchanged when sharing the recognition helper.

First prove explicit immediate rectangular applied cylinder join and
sphere cut with real public move expressions. Check source ownership,
exact emitted primitive feature reference, a single receiver, and no
independent tool body or Combine. Compare plans for literal and
parameterized placement, one and several moves, different anchors,
and signed axes. Include source-reuse, copy and unsupported transform
refusals. Verify count-one growth, both grid pitches, length/width
edits and save/reopen with independent measurements as in these
probes. Then separately decide how the same helper can be reused by
the ordinary pattern tool route after S158 acceptance. Do not change
neutral serialization or existing public signatures. No step number
or implementation authorization is inferred from this research.

## Additional count-one and signed-axis evidence

Run 49100337926 on S158 at ee8a7b9a passed both geometry probes.
One initial member remains editable; counts 1→2→1→2 preserve
actual stations, including reversed XY spherical cut and negative-Z
cylinder with a parameterized height and bottom anchor. Saved length,
width and height edits match independent volumes and section points.
The ordinary public source lowering remains unimplemented.

The actual current catalog DrillTemplate first cuts four half-cylinder
round marks, then removes only additional spherical material at each.
The follow-up probe measures the union of the through mark and half
sphere cap, not the full sphere subtraction on untouched stock.
Its pitch derives from PCB length plus the end extension, as in the
actual model. This is separate engine-level research.

## Actual round mark overlap

Run 49100534538 at baaf992f on S158 passed the four half-cylinder
marks followed by repeated spherical reliefs. Independent union volume
and bottom ray sections passed through PCB length and width edits and
saved reopening. The direct applied feature route is feasible even
when the original relief overlaps existing through-cut geometry.

The next probe checks the actual current public moved-cylinder and
moved-sphere paths, rather than inferring a public limitation from
command-level research. S159 merged at 945fe672; permanent pending
when this research was prepared. No implementation changes.

## Current public behavior — measured correction

Run 49100751773 on merged S159 (research head 79de8b02) passed both
baseline cases. The public symbolically moved cylinder join is refused
at backend translation with BACKEND_UNSUPPORTED_OPERATION. The public
symbolically moved sphere cut and rectangular repeat actually works for
the measured simple plate, via an independently created and moved sphere,
then a consuming Combine whose feature is repeated. Independent volume,
all four relief depths, length and width edits and saved reopening pass.
The earlier command-level result must not be interpreted as evidence that
the public sphere repeat is unsupported. Direct receiver-bound sphere
lowering would be an optimization / history simplification, not a
prerequisite to repeating the measured sphere cut. The actual full drill
template with preceding round marks and later crop has not yet been
verified through this public Combine route. Raw receiver-bound overlap
research passed separately (49100534538).

Prioritize the actual cylinder join capability gap for the next reviewed
implementation. Reassess the sphere optimization and its effect on
existing Combine behavior separately; do not broaden the change merely
because both direct commands are feasible.


## Proposed next bounded checkpoint — symbolic cylinder join repeat

Pending maintainer review; do not activate a step or change product source
from this research branch. The current public failure is specifically the
immediate applied rectangular cylinder join. Preserve the existing
public form:

```python
post = Cylinder(d=8, h=post_height_mm, anchor=Anchor.BOTTOM).move(
    x=-pcb_length_mm / 2 + 4, y=-0.5, z=2,
)
plate = plate + post
plate = plate.rectangular_pattern(
    post, count=(2, 1), spacing=(pcb_length_mm - 8, 12),
)
```

Initial scope: exact immediate singular applied source, default XY grid,
start alignment, no reversal or omission; one exclusive unnamed,
unannotated cylinder and its relative BodyMoveIR chain. Keep the outer
authored operand identity for source selection. Do not interpret equal
geometry as the same authored tool. Retain the cylinder axis, anchor,
dimension and coordinate expressions. Count includes the original and
count one remains editable. No ordinary symbolic-pattern Boolean operand,
named selection, transformed group, rotation, shared tool, copy, new
mirror mode or new public signature. Unrelated ordinary Boolean operations
and the already working moved-sphere cut route remain unchanged.

Implementation review points:

- Eligibility in pattern_sources.py must require the singular immediate
  operation reference, not broaden the additive group predicate. Use
  a single recognition routine for the admissible move chain.
- _CopyPlan.direct_pattern_sources also includes mirror/group demands;
  membership alone is not sufficient to opt a join into this new
  lowering. Record or pass the exact qualified rectangular demand,
  without altering other demand classifications.
- The S158 material-ownership preflight must check the complete chain
  and terminal cylinder for independent use, including roots and owners.
  Reject metadata on any consumed chain node. Do not consume a shared
  cylinder merely because only the outer move is exclusive.
- Compose offsets with add_scalar and primitive_center_coordinates,
  including each wrapper position. Reuse apply_primitive(center=...)
  on the original terminal primitive and actual receiver. Bind its
  observed feature index to the authored join, then use existing
  emit_pattern and resolve_feature_spans. No frozen coordinates,
  synthetic shape, temporary tool body or Combine for this route.
- Source tests must check exact symbolic center/anchor, signed axis,
  multiple moves, preserved authored IR, exact feature index and
  pre-execution refusal of independent uses, metadata, unsupported
  operations and source references. Retain existing tests for all
  unaffected routes.
- Measured adapter and public component cases must independently verify
  station centers, post tops, receiver bounds and volumes through
  count 1→2→1→2, PCB length, width, diameter/height, both pitches and
  saved reopen. Compare the command-level evidence above; do not
  replace measurements with plan-only assertions.
- Full Ready, owner integration, permanent primary and immutable archive
  follow the normal acceptance sequence. Catalog migration is separate.


## Complete BusPrint DrillTemplate replay (2026-12-13)

Focused geometry run 49101587420 (head be926ffd) passed FULL, LEFT and
RIGHT consumer-shaped cases, 3/3 in 12.19 s test execution. Exact
catalog template blob b644da7de6bf6526584cc1023db58eabfbe6536e and
nominal dimensions blob b14fece6b7d278a1e0923cbb2c275871568358ec are
reproduced with the imported constants inlined and only the four
spherical relief cuts replaced by one cut plus existing applied
rectangular repeat. Prior through marks and later crops remain.

The independent catalog nominal volumes (4835.884302947845 mm³ full,
1881.9421514739222 mm³ each end), bounds, open mark centers, diamond
and spherical relief floor heights, appearance and length 64→68→64
with save/reopen all passed. Exactly one sphere command and three
solid rectangular patterns (two existing drilling patterns plus
the relief repeat) were observed. This witness does not replace the
catalog bore-wall assertions or its acceptance workflow.

Initial focused selection needed the research module mapped in the
inventory; the geometry then passed. Verification tooling separately
required an explicit Given/When/Then test contract, added without
changing geometry assertions. Product implementation, production
runtime and catalog remain unchanged. No moved-sphere capability change
is needed for these measured template variants; retain the cylinder
join as the next proposed checkpoint.


### Consumer acceptance witness for the cylinder proposal

The current BusPrintBase catalog source (blob
19da0e950846ad2644401e6fe763cc35f42063e0) raises the six spacer stations
together in a face sketch. Preserve that existing catalog implementation.
For an isolated consumer-shaped witness after the proposed bounded
library implementation, replace only _add_spacers with two immediate
cylinder join/repeat pairs:

```python
inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
inner = Cylinder(
    d=self.inner_boss_diameter_mm, h=self.spacer_height_mm,
    anchor=Anchor.BOTTOM,
).move(x=-inner_x, y=self.hole_y_offset_mm, z=self.base_thickness_mm)
body = body + inner
body = body.rectangular_pattern(
    inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
)
outer = Cylinder(
    d=self.outer_boss_diameter_mm, h=self.spacer_height_mm,
    anchor=Anchor.BOTTOM,
).move(x=-outer_x, y=-self.outer_hole_pitch_mm / 2, z=self.base_thickness_mm)
body = body + outer
return body.rectangular_pattern(
    outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
)
```

This tests a second immediate qualified join on the earlier patterned
receiver, symbolic XYZ and primitive dimensions, and the unchanged
later bore operations. Use the independent catalog reference
505baf705561a58a1157c9cf2da0e2a01e4eb65f: one closed body,
nominal 3003.0371434285585 mm³; six through bores with radius 1.7 mm and
z interval 0..4 mm; exact bounds and center stations. Change PCB length
64→68→64 and reopen. Independent edited volume follows
2*((length+18)*25-2*18*14-20*14+2*5*9)
+2*pi*(2*4**2+4*3.5**2)-6*4*pi*1.7**2.
Keep the existing catalog bore-wall and saved-edit checks, rather than
accepting volume alone. This is a proposed witness, not tested support
or a catalog migration.
