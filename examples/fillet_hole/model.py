from forge import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
