"""Normalize authored construction-plane scalars at the frontend boundary."""

from cbpf.frontend.parameters import Expression, dimension_value
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, add_xyz, scalar_coordinates
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import ConstructionPlane


def plane_intent(plane: ConstructionPlane) -> ConstructionPlaneIR:
    """Keep only typed neutral coordinates and ordered rotations."""
    origin: ScalarXYZ = (0, 0, 0)
    for move in plane.moves:
        origin = add_xyz(origin, _xyz(move))
    rotations = tuple(_xyz(angles) for angles in plane.rotations)
    return ConstructionPlaneIR(plane.base, origin, rotations)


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
