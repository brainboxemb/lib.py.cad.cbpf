# Selected-face Draft — feasibility (#999)

Maintainer priority 2026-12-12: after S154, before ordinary patterned
Boolean tools #483. S154 merged at cb4b4c08; permanent run 49031003565
is independent. This is diagnostic work only. Do not change public
API, IR, production source, pins or the accepted milestone.
Do not merge the separate tapered extrusion research #990 as a substitute.

## Pinned SolidCraft contract

SolidCraft 0.61.0, 4779e45a4dc7e81bded1b43a708281fc55cd3988.
The command `solid.draft` takes nonempty face points or observed names,
angle expression, neutral plane (standard name, named construction plane,
or origin/normal), optional pull direction and explicit body.
The kernel tilts planar faces parallel to the pull around their
intersection with the neutral plane; positive angles lean in along
pull. Zero and angles too close to 90 degrees are refused.
An inclined dovetail flank in the YZ section is still parallel to X
before drafting along X. No need for a loft or an all-edge taper.

## Independent geometry witnesses

Extrude a trapezoid on YZ along X from 0 to L=20 mm, height H=6,
bottom width W=12, flank slope k=0.5. At any z, the undrafted half-width
is W/2+k*z. A rectangle is the special case k=0. Draft both side
faces about neutral x=a, pull sign s=+1 or -1. The predicted half-width
at x,z is W/2+k*z-s*(x-a)*sqrt(1+k*k)*tan(angle).
Volume is L*(W*H+k*H*H)-2*H*L*s*(L/2-a)*sqrt(1+k*k)*tan(angle).
Verify the unchanged z=0/H and x=0/L planes, exact receiver identity,
the two independently sampled flank sections and the closed volume.
Use named face observations in one case and explicit points in another.
Exercise signed angle edits and reopen, offset neutral and reversed pull.
No tolerance relaxation or generated reference guessed by name.

## Public design questions

Proposed receiver method `body.draft(angle, faces=..., neutral_plane=...)`.
Reuse existing Face/Faces references where applicable, plus explicitly
selected owner-local face points if needed for inclined noncardinal faces.
Existing cardinal selection alone cannot identify inclined trapezoid flanks.
Do not add an independent face-selection framework or pretend an inclined
face is cardinal. Compare the existing construction plane and direction
contracts; initially limit to demonstrated selections and planes.
Public spelling and exact scope require review. Grouped cut/join pattern
and mirror are separate feasibility cases; a Draft feature is not a
seed extrusion. Do not claim a group is supported from the prism test.
