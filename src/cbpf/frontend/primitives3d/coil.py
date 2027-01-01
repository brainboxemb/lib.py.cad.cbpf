"""Circular wire coils about the Z axis."""

from cbpf.frontend.operations.profile_path import coil
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.shared.geometry.axis import Axis


def Coil(
    *,
    d: Scalar,
    section_d: Scalar,
    axis: Axis = Axis.Z,
    pitch: Scalar | None = None,
    height: Scalar | None = None,
    turns: Scalar | None = None,
    name: str | None = None,
) -> Shape3D:
    """Wind round wire about Z using exactly two of pitch, height and turns.

    Args:
        d: Diameter of the wire centerline in mm.
        section_d: Wire diameter in mm.
        axis: Helix axis, currently Axis.Z.
        pitch: Axial rise per turn in mm.
        height: Centerline rise in mm. Overall height includes the wire diameter.
        turns: Positive number of turns, including fractions.
        name: Optional body name.

    Returns:
        One helical solid.
    """
    return coil(None, axis, pitch, height, turns, name, d=d, section_d=section_d)
