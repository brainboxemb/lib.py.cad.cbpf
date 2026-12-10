from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)

model = profile.revolve(axis=Axis.X, name="Turned")
