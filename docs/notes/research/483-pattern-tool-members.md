# Pattern tool membership research (#483)

Diagnostic only for P3 Result Cardinality and Ownership. Existing public
body-pattern results remain terminal. Do not edit product source, public
API, neutral IR, active milestone, acceptance tests or dependency pins.

## Questions

SolidCraft 0.61.0 accepts a list of named bodies in solid.combine.
Does consuming every observed result of an independent body pattern
retain the association when a parameter edit changes the count? Does it
work for both join and cut, and through save and reopen?

## Witness

Use a 60 x 40 x 5 mm plate, x=0..60, y=0..40, z=0..5. Independent
cylindrical seed r=2 at (10,15), linear pattern with original included,
count=3, pitch=10. Join seed starts at z=4, height=8; cut seed starts at
z=3, height=5. Use the existing neutral terminal pattern to construct
the plate and observed tools. Bind all measured tool names explicitly
to one solid.combine command; do not guess generated names.

For join, expected receiver volume is 12000 + N*pi*4*(H-1).
For cut, with H>=2, it is 12000 - N*pi*4*2. Verify the closed receiver,
exact identity, consumption of all tools and cylindrical axis stations.
Reopen and edit pitch 10 to 12 and height (8 to 9 or 5 to 6) with count
fixed; check the same identities and independent geometric expectations.
Save the initial result and separately change count 3 to 4 and 3 to 2
from that model, including restoration and saved reopen where accepted.
Capture actual volume, geometry, feature and live body inventory and
parameter errors. A failed or partial count update is a research result,
not an accepted modeling capability. Do not hide a rebuild error or
pretend static tool names denote a dynamic set.

This witness does not establish the attached annular Raspberry Pi
case, arbitrary group operations or stable public member selectors.
No integration or milestone assignment is proposed.

## Measured result — 2026-12-12

Focused run 49025642770 at 7f68f5cc, artifact 16638139458, inspected
pattern-members.json for both join and cut. Both tests executed
successfully (2 passed, 3.43 s). Fixed tool membership is viable,
but it is not an associative whole-set selection.

| Edit | Join receiver mm³ | Cut receiver mm³ | Observed result |
| --- | ---: | ---: | --- |
| Initial count 3 | 12263.893782901545 | 11924.601776313848 | One closed Plate; all three tools consumed |
| Pitch and height independently changed and restored | matches formula | matches formula | One Plate; all requested axes |
| Count 3 to 2 | 12175.929188601029 | 11949.734517542565 | One Plate, two stations; reopen correct |
| Count 2 to 3 | 12263.893782901545 | 11924.601776313848 | Restored |
| Count 3 to 4 | 12263.893782901545 | 11924.601776313848 | Plate unchanged and separate Tool (4) |
| Count 4 to 3 | 12263.893782901545 | 11924.601776313848 | Restored |

Growing count creates an unconsumed fourth body (join 100.53096491487331
mm³; cut 62.831853071795805 mm³). SolidCraft reports no parameter
errors. Saving and reopening preserves the unintended extra body and
only three material stations. Shrinking and restoring the original
slots works. This is a silent geometry/membership gap, not an ordinary
command refusal. A fixed Combine list cannot satisfy the full
parameter-driven pattern contract in #483.

Do not expose a dynamically editable count for this implementation.
Investigate an exact internal lowering to an already supported applied
feature repeat when the ordinary tool composition is provably equivalent
(e.g. one unshared seed and one receiver). That route must preserve the
original independent tool geometry intent, station dimensions, count,
pitch, feature order and all owner boundaries; it is not permission to
rewrite every Boolean pattern as a feature pattern. Test the direct
applied alternative separately and compare against this witness. Keep
the general body-set/participant contract distinct.

## Applied-feature alternative — measured comparison

Focused run 49026508003 at 75341c793890ad9365b11cbacfe02ed8b51d6d88:
4 CAD tests passed, including both independent-tool diagnostics and both
existing applied-feature alternatives. For join and cut, the latter
retain one closed Plate with no extra body through count 3→4→2→1→3,
pitch and height edits, saved reopen and restoration. Independent volume,
axis positions and bounds all pass. Command evidence contains the exact
applied cylinder feature and one feature pattern, no separate Combine.
The diagnostic uses the existing operation reference for join and legacy
cut source step for cut; no public behavior or selector was changed.
Earlier attempts failed during selector validation, not CAD execution.

This supports investigation of a narrowly equivalent lowering for one
unshared tool and one receiver. It does not prove equivalence for a
station that ceases to intersect the receiver, for an attached annular
profile, or for shared tool sets or arbitrary multi-body ownership.

## Disjoint station boundary

Run 49026671057 at ad5e16c5, artifact 16638923952, records the applied
alternative with pitch edited from 10 to 30. The third station is x=70,
wholly outside the plate ending at x=60. Both parameter replies report
errors=[]; the distinction is in the feature timeline warning.

- Join: one reported named Plate, volume 12276.460153515904 mm³,
  maximum x=72. SolidCraft explicitly warns that Plate is now in two
  separate pieces. One reported body name and a closed-body check do
  not prove connected material or reject a disjoint join.
- Cut: one Plate, volume 11949.734517542565 mm³, the expected two-pocket
  result. SolidCraft warns that one of two cut copies removes no material.
- Restoring pitch 10 recovers the independent three-station result in
  both cases; all four focused tests passed.

A safe ordinary-join lowering needs an explicit connected-material /
warning policy; checking result tuple length alone is insufficient.
Do not implement a Python geometry classifier or treat every warning as
an error. A nonintersecting cut can legitimately remove no material;
its contract needs separate treatment. The saved-document parameter
edit path must be considered as well as initial execution. No new
product behavior is admitted by this diagnostic.

## Attached annular mounting-post alternative

Focused run 49026984261 at b7984ca7b4010ab015e030e0f5f919088db98eb4
passed all five CAD cases and all selected CI jobs. The attached
annular test uses the same rounded shell, seed location, diameters and
2×2 layout as the Raspberry Pi request. Through a pitch reduction to
29 mm, x count grows from 2 to 3 (six posts), later falls to 1 (two
posts), regrows to 3 and restores to 2. Height 4→5→4, wall 2→3→2,
pitch and every saved count reopen, including final restored reopen,
pass independent closed volume, bounds, bore bottom and annular top
height checks. One exact applied extrusion and one feature pattern
retain Tray; no Combine or separate post bodies.

This completes the proposed bounded alternative witnesses for #483,
not the public ordinary-tool-set implementation. The strict disjoint
join policy, ordinary lowering eligibility, shared-set ownership and
exact first P3 checkpoint are still review decisions.

## Overlapping station equivalence — additional witness

The proposed ordinary rectangular cylinder tool does not require the pitch
to exceed the tool diameter. For three radius-2 disks at pitch 3, compare
the existing independent body-pattern and fixed membership Combine with
the associative applied repeat for both join and cut. The independent
area formula is N*4*pi - (N-1)*[8*acos(p/4) - p/2*sqrt(16-p^2)] for
p<4, otherwise N*4*pi. Because the centers are collinear, it remains
valid when three disks overlap. The volume uses the previous plate and
height oracle. Check body bounds and vertical sections at all centers
and midpoints, inside and outside the footprint. In the associative
route, also edit pitch 3→1.5→6→10→3, grow and shrink count, including
count one, with save/reopen. The static route remains diagnostic only;
no claim of dynamic membership. Do not treat geometric overlap as
supported merely because the command returns success.
