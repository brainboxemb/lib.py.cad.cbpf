from cbpf import Assembly, Box, Component, Parameter

plate_y_mm = Parameter("plate_y_mm", 8)
plate_z_mm = Parameter("plate_z_mm", 0)

with Assembly("Display") as model:
    with Component("Screen"):
        Box(80, 10, 50)
    with Component("Plate") as plate:
        Box(80, 2, 50)
    plate.at(y=plate_y_mm, z=plate_z_mm)

model.configure(
    active="Front",
    columns=(plate_y_mm, plate_z_mm),
    rows={
        "Front": (8, 0),
        "Rear": (-8, 0),
        "Below": (0, -55),
        "Service": (25, 0),
    },
)
