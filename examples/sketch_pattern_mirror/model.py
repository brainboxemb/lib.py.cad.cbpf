from forge import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
