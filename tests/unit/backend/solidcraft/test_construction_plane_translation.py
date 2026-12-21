"""Verify SolidCraft lowering of equivalent authored plane histories."""

from cbpf.backend.solidcraft.translators.construction_plane import plane_commands
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR, add_scalar
from cbpf.shared.geometry import Plane


def test_equivalent_plane_move_histories_lower_to_same_commands():
    """Given: Two editable moves and their equivalent combined expression.
    When: Lower either plane with the same owner-axis rotation.
    Then: Preserve the same native commands without flattening authored IR.
    """
    height = ParameterIR("height_mm", LiteralIR(7))
    clearance = ParameterIR("clearance_mm", LiteralIR(2))
    individual = ConstructionPlaneIR(
        Plane.XZ, moves=((2, 0, height), (0, 3, clearance)), rotations=((0, 30, 0),)
    )
    combined = ConstructionPlaneIR(
        Plane.XZ,
        moves=((2, 3, add_scalar(height, clearance)),),
        rotations=((0, 30, 0),),
    )
    assert individual.moves != combined.moves
    assert individual.frame_key() == combined.frame_key()
    assert plane_commands(combined, "Plane") == plane_commands(individual, "Plane")
