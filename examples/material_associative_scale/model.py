from cbpf import Anchor, Box, ScalePivot

stock = Box(20, 10, 4, anchor=Anchor.FRONT_BOTTOM_LEFT)
scaled = stock.scale(0.5, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT))
model = scaled.scale((2, 1, 1), origin=ScalePivot.center())
