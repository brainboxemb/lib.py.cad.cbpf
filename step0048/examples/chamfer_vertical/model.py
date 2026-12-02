from forge import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
