from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ).move(x=5)
