from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
