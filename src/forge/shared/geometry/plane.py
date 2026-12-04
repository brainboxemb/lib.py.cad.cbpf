"""Named, right-handed sketch planes."""

from enum import Enum

from forge.shared.geometry.frame import Frame


class Plane(str, Enum):
    """Standard right-handed sketch planes with positive named local axes."""

    XY = "XY"
    XZ = "XZ"
    YZ = "YZ"


def standard_frame(plane: Plane) -> Frame:
    """Return the neutral standard sketch basis in owner coordinates."""
    if plane is Plane.XY:
        return Frame()
    if plane is Plane.XZ:
        return Frame(x=(1, 0, 0), y=(0, 0, 1), z=(0, -1, 0))
    return Frame(x=(0, 1, 0), y=(0, 0, 1), z=(1, 0, 0))
