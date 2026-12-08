"""Explicit functional clearance and manufacturing correction."""

from cbpf import Box, Compensation, Cylinder, Hole, Vector, grow, shrink

diameter_mm = 10
CLEARANCE = 0.15
EXTERNAL = Compensation(fixed=0.05)
INTERNAL = Compensation(fixed=0.10)

Cylinder(d=shrink(diameter_mm, EXTERNAL), h=8, name="Pin")
socket = Box(20, 20, 8, name="Socket").move(x=30)
socket + Hole(
    d=grow(grow(diameter_mm, CLEARANCE), INTERNAL),
    through_all=True,
    direction=Vector(0, 0, -1),
).at(30, 0, 4)
