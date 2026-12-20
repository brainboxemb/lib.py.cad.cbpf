from cbpf import Axis, Box, Component

with Component("Part") as part:
    Box(6, 4, 4)

row = part.linear_pattern(count=3, spacing=15, direction=Axis.X)
model = row
