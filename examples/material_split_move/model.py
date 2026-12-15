from cbpf import Anchor, Box, Keep, Plane

model = (
    Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ, keep=Keep.POSITIVE).move(y=15)
)
