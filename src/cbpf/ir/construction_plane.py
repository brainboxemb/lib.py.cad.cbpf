"""Backend-neutral reusable owner-local plane intent and exact reflection."""

from dataclasses import dataclass, field

from cbpf.ir.coordinates import (
    ScalarValue,
    ScalarXYZ,
    add_xyz,
    rotate_vector,
    scalar_coordinates,
    scalar_rotation_angles,
    subtract_xyz,
)
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.parameter import DimensionedLiteralIR
from cbpf.ir.scalar import (
    BinaryIR,
    FunctionIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_scalar,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import Frame
from cbpf.shared.geometry.plane import Plane, standard_frame
from cbpf.shared.geometry.rotation import rotation_matrix


PlaneFrameKey = tuple[Plane, ScalarXYZ, tuple[ScalarXYZ, ...]]


@dataclass(frozen=True)
class ConstructionPlaneIR:
    """A standard basis with individual owner-axis moves and rotations."""

    base: Plane
    moves: tuple[ScalarXYZ, ...] = ()
    rotations: tuple[ScalarXYZ, ...] = field(default=(), metadata={"unit_role": "deg"})

    def __post_init__(self) -> None:
        """Validate all coordinates and angles without discarding expressions."""
        if not isinstance(self.base, Plane):
            raise ForgeError(
                "INVALID_PLANE", "Expected standard base.", "model_definition"
            )
        for groups in (self.moves, self.rotations):
            if not isinstance(groups, tuple) or any(
                not isinstance(values, tuple) or len(values) != 3 for values in groups
            ):
                raise ForgeError(
                    "INVALID_PLANE", "Expected ordered XYZ tuples.", "model_definition"
                )
        object.__setattr__(
            self, "moves", tuple(scalar_coordinates(*move) for move in self.moves)
        )
        object.__setattr__(
            self,
            "rotations",
            tuple(scalar_rotation_angles(*angles) for angles in self.rotations),
        )

    @property
    def origin(self) -> ScalarXYZ:
        """Calculate the origin without replacing the authored displacement calls."""
        result: ScalarXYZ = (0, 0, 0)
        for move in self.moves:
            result = add_xyz(result, move)
        return result

    def frame_key(self) -> PlaneFrameKey:
        """Return the existing evaluated frame equivalence for CAD plane reuse."""
        return self.base, self.origin, self.rotations

    def basis(self) -> Frame:
        """Evaluate the current basis for inspection, not native lowering."""
        frame = standard_frame(self.base)
        for angles in self.rotations:
            x, y, z = (scalar_value(value) for value in angles)
            matrix = rotation_matrix((x, y, z))
            frame = Frame(
                x=rotate_vector(matrix, frame.x),
                y=rotate_vector(matrix, frame.y),
                z=rotate_vector(matrix, frame.z),
            )
        return frame

    def normal(self) -> ScalarXYZ:
        """Preserve the exact symbolic normal used for reflected origins."""
        if not any(
            isinstance(value, ScalarIR) for angles in self.rotations for value in angles
        ):
            return self.basis().z
        x: ScalarValue
        y: ScalarValue
        z: ScalarValue
        x, y, z = standard_frame(self.base).z
        for rx, ry, rz in self.rotations:
            c, s = _trig(rx)
            y, z = (
                _difference(_multiply(c, y), _multiply(s, z)),
                add_scalar(_multiply(s, y), _multiply(c, z)),
            )
            c, s = _trig(ry)
            x, z = (
                add_scalar(_multiply(c, x), _multiply(s, z)),
                _difference(_multiply(c, z), _multiply(s, x)),
            )
            c, s = _trig(rz)
            x, y = (
                _difference(_multiply(c, x), _multiply(s, y)),
                add_scalar(_multiply(s, x), _multiply(c, y)),
            )
        return x, y, z

    def reflect(self, point: ScalarXYZ) -> ScalarXYZ:
        """Reflect p as p - 2 n dot(p - origin, n), retaining dependencies."""
        normal = self.normal()
        relative = subtract_xyz(point, self.origin)
        distance: ScalarValue = 0
        for value, direction in zip(relative, normal, strict=True):
            if isinstance(direction, ScalarIR) and not isinstance(value, ScalarIR):
                value = DimensionedLiteralIR(value, "mm")
            distance = add_scalar(distance, _multiply(value, direction))
        x, y, z = (
            _difference(value, scale_scalar(_multiply(distance, direction), 2))
            for value, direction in zip(point, normal, strict=True)
        )
        return x, y, z

    def to_dict(self) -> dict[str, object]:
        """Retain authored plane intent rather than engine feature identifiers."""
        return {
            "type": "construction_plane",
            "base": self.base.value,
            "moves": [
                [dimension_dict(value) for value in move] for move in self.moves
            ],
            "rotations": [
                [dimension_dict(value) for value in angles] for angles in self.rotations
            ],
        }


def _multiply(a: ScalarValue, b: ScalarValue) -> ScalarValue:
    if not isinstance(a, ScalarIR):
        return scale_scalar(b, a)
    if not isinstance(b, ScalarIR):
        return scale_scalar(a, b)
    return BinaryIR("*", a, b)


def _difference(a: ScalarValue, b: ScalarValue) -> ScalarValue:
    return add_scalar(a, scale_scalar(b, -1))


def _trig(angle: ScalarValue) -> tuple[ScalarValue, ScalarValue]:
    if not isinstance(angle, ScalarIR):
        matrix = rotation_matrix((angle, 0, 0))
        return matrix[1][1], matrix[2][1]
    return FunctionIR("cos", (angle,)), FunctionIR("sin", (angle,))
