from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
