from forge import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
