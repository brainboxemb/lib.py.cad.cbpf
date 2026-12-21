from cbpf import Anchor, Box, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
