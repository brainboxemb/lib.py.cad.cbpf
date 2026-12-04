from forge import Box, Cylinder, Plane

source = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = source.mirror(Plane.YZ) - Cylinder(d=4, h=20).move(x=-15, y=8)
