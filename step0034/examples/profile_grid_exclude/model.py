from forge import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=nx_count,
        count2=ny_count,
        spacing=pitch_mm,
        alignment="center",
        alignment2="center",
    )

model = plate - sketch.extrude(
    through_all=True, profiles=grid.exclude([(0, 0), (8, 6)])
)
