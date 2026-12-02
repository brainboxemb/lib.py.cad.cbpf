from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") - Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
