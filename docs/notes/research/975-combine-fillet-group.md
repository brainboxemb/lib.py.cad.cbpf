# Detached sketch cut and dependent fillet group (#975)

Research only, follow-up to P1. The existing public circular feature
pattern accepts an ordered source list, but the SolidCraft translator
rejects a selected step with a separate consumed tool. This experiment
does not remove that guard or alter the public API.

## Witness and independent expectation

Use a centered 80 x 80 x 10 mm plate. An independent XY sketch has a
diameter 6 circle centered at (20, 0), plane offset -10 mm, extruded
20 mm; subtract it and apply R0.5 to its upper bore rim. The actual
current translation creates a separate extrusion, Combine cut and
fillet. Compare a control with a direct top-face sketch cut. Select
the exact observed cut and fillet feature names in order and execute
one SolidCraft circular feature pattern with original included, count
4, full 360 degrees about the owner Z axis.

Measure one closed Plate, unchanged bounds, exact bore axis stations
(20,0), (0,20), (-20,0), (0,-20), cylinder heights t-c, and volume
6400*t - N*[pi*r^2*t + 2*pi*r*A + 2*pi*M], where
A=c^2*(1-pi/4) and M=c^3*(5/6-pi/4). Use the same independent
oracle for both variants. Check actual feature identities, no surviving
tool body, saved count 4 to 3 to 6 to 4, radius and fillet size edits
and reopen. Record a SolidCraft refusal or incorrect result as such;
a successful command response alone is not geometric proof.

The direct top-face control is not evidence that a detached single
profile may always be lowered directly. A successful Combine group
does not by itself establish the six-lobed Star Knob vertical grip
junctions or general feature history support. Follow up on that exact
consumer case, with independent verification, before any public claim.
Preserve existing behavior and all approved checks. No new milestone,
product source, dependency, generated output or catalog changes.
