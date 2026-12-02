from forge import Box, Component, Parameter
shared_mm = 60
with Component('Left') as left:
    Box(shared_mm, Parameter('left__depth_mm', 40), 10)
left.at(x=-100)
left.copy(name='Copy').at(x=0)
with Component('Right') as right:
    Box(shared_mm, Parameter('right__depth_mm', 30), 10)
right.at(x=100)
