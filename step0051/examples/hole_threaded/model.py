from forge import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") - ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
