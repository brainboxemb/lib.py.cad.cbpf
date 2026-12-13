# Draft on an offset negative extrusion — research (#999)

Diagnostic continuation of #1000, based on the merged S155 source
`b26e7ee52e4f24474c2ec26fea94b6eeb31a364a`. Do not merge this
research or advance the active step. Public Draft selection remains
cardinal until a new contract is approved and qualified.

The Acrylic Letter Clamp uses offset YZ sketches extruded in the
negative X direction. The previously successful named profile-side
witness used an unshifted positive extrusion. Test the actual missing
orientation with the existing named contour observations, using the
actual sketch curve IDs and the intersection of exact cap face pairs.
Use the identified two straight sloping faces in the SolidCraft Draft
command, not point guesses. Retain the unrelated body.

Use a trapezoid centered at Y=-15 mm, bottom half-width 6 mm,
height 6 mm, top half-width 3 mm and outer X=24 mm. Length L
is an independent parameter; the prism spans X=24-L to X=24.
For pull -X and neutral X=a, its expected half-width at (x,z) is

    6 - 0.5*z - (a-x)*sqrt(1.25)*tan(angle).

The expected closed volume is

    L*54 - 12*L*(a-24+L/2)*sqrt(1.25)*tan(angle).

Check both flank sections at interior sample stations, both X caps
and the unchanged top/bottom planes, the neutral section where it
lies inside the solid, closed volume and unchanged unrelated body.
Edit signed angle, source length and the construction-plane offset
using the existing parameter commands, including save/reopen and
restore. Preserve the existing numerical tolerances.

This only establishes direct SolidCraft behavior and the existing
cap-provenance mapping for a negative extrusion. It does not qualify
public SegmentReference selection, the male key's separate vertical
neck faces, or the complete cut/join pattern and mating clearance.
Do not modify consumer geometry, SCPF, the public API or acceptance
gates. The earlier #1000 research branch is preserved unchanged.

## Orientation result and composition follow-up

Focused run 49081893221 at b09addfbc passed the negative-extrusion
witness, including all saved length, plane and angle edits. The first
run 49081838050 stopped before CAD execution because the probe was
not registered in the existing qualification inventory; registration
was corrected without changing any assertion.

Separately test the already implemented cardinal Draft as a detached
Boolean tool, through the current CBPF neutral adapter rather than
direct SolidCraft commands. Use the existing applied-source contract
and no changes to eligibility. A 20 x 8 x 6 tool starts at X=2 and
extends to X=22; its two drafted sides have half-width
4 - (x-2)*tan(angle). The 44 x 60 x 12 stock is centered at Z=6.
The cut removes six mm of height, and the join adds five mm outside
the stock, preserving a one mm overlap. Independently verify volume
and station sections on the same closed stock for cut, join and
the legacy cut pattern, including angle edits and pattern count edits.
Inspect actual Combine and pattern identity in the adapter output.
The existing linear additive and multi-source mirror eligibility
guards are separate; report exact refusal, not broad support.
This is diagnostic only and does not change public or neutral contracts.

The focused run 49082174806 at c6f52391 passed all five selected
cases: orientation, cut, join, cut repeat and the explicit planning
restrictions. The cut repeat binds the actual consuming Combine
feature, not the Draft feature. Linear additive repetition and the
cut/pattern mirror group are refused by the current planner. The
verification module found a missing Given/When/Then contract in the
planning diagnostic; 03b570a3 corrected its description without
changing assertions, and run 49082354442 passed primary and verification.

## Male key shoulder investigation

The actual six-sided male key has straight vertical neck segments
above its inclined flanks. Compare the geometry if only the two
inclined faces are drafted or if the two neck faces are also drafted
at the same angle. Do not select either design on the maintainer's
behalf. A diagnostic section has height H=6, bottom half-width
B=5, neck half-width N=3, flare magnitude k=0.5 and length L=12,
extruded toward -X from X=24. The initial shoulder is at Z=4.

At insertion travel d=24-x, for signed Draft angle a and pull -X:
b=-tan(a)*sqrt(1+k*k), n=-tan(a) for four selected faces, otherwise
n=0. The expected half-width is max(N+n*d, B+b*d-k*z).
The shoulder is (B-N+(b-n)*d)/k. Restrict the witness angles to
+/-3 degrees so the shoulder remains within the original height.
Independent volume is
2*H*(N*L+n*L*L/2) +
((B-N)^2*L+(B-N)*(b-n)*L^2+(b-n)^2*L^3/3)/k.
Check both faces at sections on each side of the predicted shoulder,
unchanged bottom/top and X bounds, closed volume and angle edits.
Any solver refusal is evidence of a separate limitation; do not
relax the required geometry. No change to public API or catalog.

Run 49082520097 stopped in change classification: the DEV documentation
merge raced the pull request event, so the checkout parents did not match
its event base/head. No CAD case ran; retain all gates and retry on the
current base with a fresh head.
