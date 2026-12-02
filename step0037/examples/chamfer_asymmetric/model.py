from forge import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(
    distance_mm, distance2=distance2_mm, flip=True, edges=FRONT + LEFT
)
