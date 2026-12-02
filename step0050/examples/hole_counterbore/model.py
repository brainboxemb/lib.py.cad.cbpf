from forge import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") - CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
