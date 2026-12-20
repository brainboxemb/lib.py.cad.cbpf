from cbpf import Axis, Box

count_count = 4
extent_mm = 90

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, extent=extent_mm, direction=Axis.X)
