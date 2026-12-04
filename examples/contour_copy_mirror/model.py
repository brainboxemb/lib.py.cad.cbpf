from forge import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
