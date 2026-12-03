from forge import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
