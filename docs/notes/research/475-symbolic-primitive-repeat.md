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
