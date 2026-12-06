from cbpf import Box, Cylinder, feature

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
with feature("panel_pin") as pin:
    model = body - cutter

model.suppress_when(pin, size_mm, below=60)
model.set(size_mm=50)
