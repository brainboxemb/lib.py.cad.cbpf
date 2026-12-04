from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
