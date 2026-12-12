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
