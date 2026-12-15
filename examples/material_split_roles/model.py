from cbpf import Anchor, Box, Plane

parts = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
left = parts.negative.move(x=-15)
right = parts.positive.move(x=15)
