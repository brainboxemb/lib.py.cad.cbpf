from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
