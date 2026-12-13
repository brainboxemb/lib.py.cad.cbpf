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
