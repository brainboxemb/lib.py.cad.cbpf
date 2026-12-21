from cbpf import Box, Cylinder, Plane

plate = Box(60, 40, 10)
cutter = Cylinder(d=8, h=20).move(x=15, y=8)
cut = plate - cutter
model = cut.mirror(Plane.YZ, source=cutter)
