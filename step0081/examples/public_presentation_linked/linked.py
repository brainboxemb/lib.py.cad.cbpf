from forge import Box, Component
with Component("Plate") as plate:
    Box(20, 10, 5, name="Part").with_material(
        "PETG prototype", density_g_cm3=1.27, color="#30343B"
    ).with_appearance("#B80D0A")
second = plate.copy()
third = second.copy()
