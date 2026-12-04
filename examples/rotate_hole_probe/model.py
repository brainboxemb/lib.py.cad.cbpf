from forge import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90) - Cylinder(d=4, h=20).move(x=-8, y=15)
