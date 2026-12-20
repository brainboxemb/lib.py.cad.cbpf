from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 4
extent_mm = 90

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        extent=extent_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
