from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
