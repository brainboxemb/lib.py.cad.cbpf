from cbpf import Box, Component

length_mm = 250
width_mm = 27
with Component("Rail") as model:
    Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
