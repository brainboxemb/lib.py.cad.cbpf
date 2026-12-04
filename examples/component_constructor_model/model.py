from forge import Box, component


@component
class Plate:
    def __init__(self, width_mm=60, depth_mm=40, height_mm=10):
        self.width_mm = width_mm
        self.depth_mm = depth_mm
        self.height_mm = height_mm

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
