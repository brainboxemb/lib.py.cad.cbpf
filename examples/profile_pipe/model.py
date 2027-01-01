from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
