# Drafted consuming Combine repeat — research (#999)

Diagnostic only, based on accepted S155 at ae84d664. Do not merge this
branch or advance the active step. S156 acceptance proceeds separately.

The existing CBPF cut repeat is proven. The missing questions are
whether SolidCraft 0.61.0 actually repeats a detached drafted join
as an applied Combine and reflects a cut plus its own linear repeat.
The planner rejects both today. Exercise the exact observed Combine
feature name and, for mirror, the observed pattern name; do not
alter the product guards in a research branch.

Use the same 44 x 60 x 12 stock and 20 x 8 x 6 cardinal Draft tool
as #1005. At original x in [2,22], half-width is
4-(x-2)*tan(angle). The cut removes 6 mm of height and the join
adds 5 mm outside the stock. For N nonoverlapping stations the volume
is 31680 +/- N*20*h*(8-20*tan(angle)); the reflected cut row removes
the same volume again. Check closed single stock, no surviving tool,
bounds and both side coordinates of three interior X sections per
station, including the reflected row. Change angle +3 to -3, count
3 to 2 to 3, restore angle, save and reopen after each change.
A successful command alone is not proof; a refusal or incorrect
volume is a failed research case, not an accepted capability.
