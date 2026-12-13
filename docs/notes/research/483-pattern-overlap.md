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
