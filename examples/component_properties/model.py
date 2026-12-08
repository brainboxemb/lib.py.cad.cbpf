from cbpf import Box, Compensation, ComponentProperties, Material, component, shrink


@component
class Pin:
    diameter_mm = 10
    properties = ComponentProperties()

    def build(self):
        return Box(shrink(self.diameter_mm, self.properties.compensation), 6, 4)


PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
PrintedPin = Pin.with_properties(PRINT)
model = PrintedPin()
