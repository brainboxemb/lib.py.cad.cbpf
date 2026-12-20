"""Normalize authored construction-plane scalars at the frontend boundary."""

from cbpf.frontend.parameters import Expression, dimension_value
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, scalar_coordinates
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import ConstructionPlane


def plane_intent(plane: ConstructionPlane) -> ConstructionPlaneIR:
    """Convert the original move and rotation groups to typed neutral coordinates."""
    moves = tuple(_xyz(move) for move in plane.moves)
    rotations = tuple(_xyz(angles) for angles in plane.rotations)
    return ConstructionPlaneIR(plane.base, moves, rotations)


def _scalar(value: object) -> ScalarValue:
    if isinstance(value, (int, float, Expression)):
        return dimension_value(value)
    raise ForgeError(
        "INVALID_PLANE",
        "Expected numeric or symbolic plane coordinates.",
        "model_definition",
    )


def _xyz(values: tuple[object, object, object]) -> ScalarXYZ:
    x, y, z = values
    return scalar_coordinates(_scalar(x), _scalar(y), _scalar(z))
