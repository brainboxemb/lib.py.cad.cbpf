"""Named, right-handed sketch planes."""

from enum import Enum


class Plane(str, Enum):
    """Standard sketch planes (XZ local Y points toward world -Z)."""

    XY = "XY"
    XZ = "XZ"
    YZ = "YZ"
