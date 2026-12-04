from forge import Box, Component, Cylinder, Rectangle2D

with Component("Plate"):
    Box(40, 20, 10) - Cylinder(d=10, h=20)

with Component("Pad"):
    Rectangle2D(10, 10).extrude(6)
