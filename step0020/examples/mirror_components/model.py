from forge import Box, Component, Plane

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ)
    right.move(y=50)

frame.move(x=100)
