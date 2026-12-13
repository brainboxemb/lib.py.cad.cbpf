# Overlapping pattern tool equivalence (#483)

Research only, on merged S157 source f4afab58. No change to product
or accepted milestone. The older #995 witness is retained on its
historical S153 research branch; the new commit there cannot run PR
checks because the branch conflicts with current DEV. Run this exact
additional probe on the current merged source instead.

Compare initial three overlapping cylinder tools via the existing
ordinary body pattern plus direct fixed membership Combine with the
existing associative applied repeat. Plate X0..60, Y0..40, Z0..5;
radius 2, centers (10+i*p,15), join from Z4 to 12, cut from Z3 to 8.
Independently calculate collinear disk union area:
N*4*pi - (N-1)*(8*acos(p/4) - p/2*sqrt(16-p^2)) for p<4,
otherwise N*4*pi. Verify volume, bounds, one closed receiver and
vertical sections at all centers and midpoints inside/outside the
union. Applied route: edit pitch and count through pairwise and
triple overlap, separated stations, count one, and restoration;
save/reopen after each edit. Static route proves initial geometry
only and is not a dynamic membership implementation.

Do not merge this research PR. S157 permanent acceptance remains
independent. Ordinary patterned Boolean lowering is still proposed.

## Measured result

Run 49090012683 at 0dbc8ea4: all four cases passed (7.25 s
CAD test execution, 30.5 s focused check). Initial static Combine and
applied repeat both match the independent overlapping union-area
oracle for join and cut. Applied count growth/shrink and pitch edits
through pairwise/triple overlap and separated stations preserve one
closed receiver, the measured sections, independent volumes, bounds
and saved reopening. This removes a potential need to constrain
pitch to exceed diameter in the proposed ordinary-tool contract.
It is not a CBPF ordinary patterned Boolean implementation.

## Outside original cut — additional boundary witness

Existing ordinary cut removes material only where overlapping. The
original pattern member may be outside the receiver while later members
intersect it. Test the current applied route with the r=2 cut seed
center x=-5, plate x=0..60 and pitch 10 or 8. Only the original is
outside; every later station is wholly in material. For count N
the expected volume is 12000-(N-1)*8*pi, including unchanged count
one. Test both initial counts one and three, count growth/shrink,
pitch edits, independent pocket bottom and saved reopening. A refusal
or wrong geometry is evidence of a route limitation, not permission
to drop the original or silently select a different seed. No product
or acceptance criteria change.

Run 49090194297 at cbb2c5f1 passed both initial counts (3.64 s
CAD test execution, 27.2 s focused check). The original unchanged
cut still owns an editable feature. Later intersecting copies remove
the independently expected volume; count one preserves the unchanged
stock. Count and pitch edits, pocket bottom, restoration and every
saved reopen passed. No artificial requirement that the first cut
must intersect the receiver is justified for this measured case.

## Non-default alignment probe (2026-12-13)

Focused run 49093756234, job 151015918352, at research head
c36d8f7347cc97eaee96517b5f47b2f2350df0bd based on merged S158
16d17cc9: 8/8 geometry cases passed. Ordinary terminal pattern
plus fixed-member Combine and explicit applied repeat agree on
physical grid stations and independent volume for joins and cuts
with mixed center/end and reversed X axes. The applied route also
retains stations after count 4→3→1→4, row count 2→3→1→2, both
pitch edits, saved reopen and restoration. Center alignment keeps
the original at its actual station, including the asymmetric even
count; do not assume half-pitch centering. The ordinary fixed-member
Combine is only an initial-geometry reference, not a dynamic solution.
The earlier failed attempts were research-branch synchronization,
missing Given/When/Then documentation and a tests-relative selector
error; these were corrected without weakening geometry assertions.
S158 ordinary Boolean lowering still deliberately rejects non-default
alignment/reversal. This evidence supports a separate scope review;
ordinary body-pattern suppression remains prohibited by neutral IR.
No accepted tests or product source changed in this research.

## Attached annulus and later front ports (2026-12-13)

Focused run 49093928720 at 397c25eb5cefd7368d1bdc8a11b0f107fa6feca8
passed the public explicit applied-pattern witness. The rounded shell
has annular posts on the exact inner-bottom face and the three actual
Pi front-port rectangles on the resulting outer-front face. Join and
cut target the same Tray, with no independent tool Combine. Independent
volume, bore/floor/post top, three open front-wall stations and intact
front wall were verified initially and after count, pitch, wall and
height edits, saved reopen and restoration. This extends the #995
applied-route evidence to a later face operation across count changes.
S159 ordinary attached-pattern operand remains a separate proposed
implementation; no product or catalog change is claimed.


## Complete Pi consumer-shaped S159 witness (2026-12-13)

Run 49101097579, head 4723042a, passed the full restored catalog
PlasticEnclosurePi source (blob 70e33350c7d9a3e302f5e1d00dc10dbdf9438ebe,
catalog DEV c50ac0a5088ec9cc8f72dfde8a67e91937abf239) with only the
mounting-post helper switched to ordinary attached pattern tool syntax.
Nominal independent volume 23844.172022030103 mm³, all five cumulative
parameter edits, restore, combined edit and saved reopening passed with
the catalog reference volumes and bounds. All five user parameters,
PETG density/mass/color, exact command inventory (including zero
solid.combine), and final closed body passed. The first run failed
because the test requested generated dimensions as well as user inputs;
the documented parameters.list filter=user corrected the query, not
the expected input set or geometry tolerance.

This is a focused library research witness, not a catalog change or
the independent catalog STEP reference comparison. No research file
belongs to the accepted S159 source snapshot.
