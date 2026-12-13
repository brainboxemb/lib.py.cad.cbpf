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

## Current-base result

Fresh #1005 replay on ae84d664 retained the exact seven research
cases and passed run 49083585991. Both two- and four-face Draft
variants preserve their independently calculated shoulder, volume
and other planes through signed angle edits and reopen. The stale
#1003 branch and evidence remain preserved.

## Nominal socket/key fit witness

Use dimensions independently transcribed from catalog PR #457,
head 899d89a6, without editing its source:
- Socket seed X=34.2, length 12.2, bottom Z=9.9, top Z=14,
  top half-width 2.1, vertical flare 0.5.
- Key seed X=33.2, length 9.2, bottom Z=10.2, shoulder Z=12.25,
  top Z=13.5, neck half-width 2.75, foot half-width 3.775.
- Relief starts at Z=12.5 (0.5 mm below the frame top), with
  half-width 2.85 at X=34.2, widening toward negative X.
- Inward travel widens each flank at 0.1*sqrt(1.25) mm/mm.
  A drafted vertical neck widens at 0.1 mm/mm. Draft angle is
  -atan(0.1) degrees after conversion from radians, pull -X.

For two flanks alone the predicted shoulder at X=24 is Z=14.30718,
above the original key top. For four selected faces it is Z=12.46718,
just below the intended Z=12.5 land. The model-designer decision is
therefore material; never silently replace four-face selection by
two-face Draft. At nominal geometry the predicted minimum unilateral
clearance over the common key/wood-support region is 0.211803 mm;
below the shoulder the nominal flank clearance is 0.336803 mm.

Measure independent socket, four-face key and relief tools using
actual face names, closed volume and measured section points. Compare
per-side aperture clearance at interior X/Z stations; use the wider
of the measured socket and relief half widths where relief is present.
This is a diagnostic of nominal mating-section geometry, not an
accepted catalog migration, physical insertion test or whole assembly
interference qualification.
