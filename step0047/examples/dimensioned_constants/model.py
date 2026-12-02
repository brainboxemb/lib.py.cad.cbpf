from forge import Axis, Box, cadmath

PITCH_MM = 100
length_mm = 250
count = cadmath.floor(length_mm / PITCH_MM)

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
