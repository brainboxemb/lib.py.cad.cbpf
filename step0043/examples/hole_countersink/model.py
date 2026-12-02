from forge import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") - CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
