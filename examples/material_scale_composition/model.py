from cbpf import Box

model = (
    Box(6, 4, 8)
    .move(x=10, y=3)
    .scale((2, 0.5, 1), origin=(2, -1, 0))
    .move(x=4)
    .rotate(z=90)
)
