from forge import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
