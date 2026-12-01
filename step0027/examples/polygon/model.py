from forge import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [(0, 0), (60, 0), (60, 20), (20, 20), (20, 40), (0, 40)],
        names=["bottom", "right", None, "inner", None, "left"],
    )

model = sketch
