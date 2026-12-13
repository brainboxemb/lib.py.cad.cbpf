from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
