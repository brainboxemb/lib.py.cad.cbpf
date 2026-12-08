"""Straight-flank dovetail with an explicit normal clearance."""

from cbpf import Anchor, Box, Polygon2D, cadmath, grow, half

clearance_mm = 0.2
SLOPE = 0.5
NORMAL_FACTOR = cadmath.sqrt(1 + SLOPE * SLOPE)
# Convert required perpendicular gap to horizontal correction on each flank.
shift = clearance_mm * NORMAL_FACTOR

Polygon2D([(-4, 0), (4, 0), (8, 8), (-8, 8)]).extrude(12, name="Rail")

socket = Box(30, 10, 12, anchor=Anchor.BOTTOM, name="Socket").move(x=40, y=5)
# Extend the cutter past the entry and both axial ends.
mouth = half(grow(7, shift))
inner = half(grow(16, shift))
tool = (
    Polygon2D([(40 - mouth, -1), (40 + mouth, -1), (40 + inner, 8), (40 - inner, 8)])
    .extrude(14)
    .move(z=-1)
)
socket - tool
