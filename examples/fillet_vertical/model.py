from forge import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
