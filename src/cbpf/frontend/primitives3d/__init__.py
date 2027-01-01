"""Frontend geometry objects and their common contract."""

from cbpf.frontend.primitives3d.box import Box
from cbpf.frontend.primitives3d.coil import Coil
from cbpf.frontend.primitives3d.cone import Cone
from cbpf.frontend.primitives3d.cylinder import Cylinder
from cbpf.frontend.primitives3d.hole import (
    CounterboreHole,
    CountersinkHole,
    Hole,
    PlacedHole,
    ThreadedHole,
)
from cbpf.frontend.primitives3d.sphere import Sphere
from cbpf.frontend.primitives3d.tapered_box import TaperedBox
from cbpf.frontend.primitives3d.torus import Torus
from cbpf.frontend.primitives3d.tube import OvalTube, RectTube, Tube
from cbpf.frontend.shapes.shape3d import Shape3D

__all__ = [
    "Box",
    "Cone",
    "CounterboreHole",
    "CountersinkHole",
    "Cylinder",
    "Hole",
    "PlacedHole",
    "Shape3D",
    "Sphere",
    "TaperedBox",
    "ThreadedHole",
    "Torus",
    "Coil",
    "Tube",
    "RectTube",
    "OvalTube",
]
