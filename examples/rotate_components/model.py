from forge import Box, Component

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).rotate(z=90)
    right.move(y=50)

frame.move(x=100)
