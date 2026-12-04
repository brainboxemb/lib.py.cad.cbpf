from forge import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
