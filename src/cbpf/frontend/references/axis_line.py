"""Public owner-local axis value for exact native revolutions."""

from dataclasses import dataclass, field

from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.coordinates import scalar_coordinates
from cbpf.ir.revolve import AxisLineIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Axis, Vector


@dataclass(frozen=True, init=False)
class AxisLine:
    """A fixed direction through a possibly parametric owner-local point."""

    direction: Axis | Vector = field(compare=False)
    origin: tuple[Scalar, Scalar, Scalar] = field(compare=False)
    _intent: AxisLineIR

    def __init__(
        self,
        direction: Axis | Vector,
        *,
        origin: tuple[Scalar, Scalar, Scalar] = (0, 0, 0),
    ) -> None:
        """Create a line in the current owner frame.

        Args:
            direction: Principal Axis or fixed nonzero Vector.
            origin: XYZ coordinates in mm, retaining length expressions.
        """
        if (
            not isinstance(direction, (Axis, Vector))
            or not isinstance(origin, tuple)
            or len(origin) != 3
        ):
            raise ForgeError(
                "INVALID_REVOLVE",
                "Expected a direction and XYZ origin.",
                "model_definition",
            )
        object.__setattr__(self, "direction", direction)
        object.__setattr__(self, "origin", origin)
        x, y, z = (dimension_value(value) for value in origin)
        object.__setattr__(
            self,
            "_intent",
            AxisLineIR(scalar_coordinates(x, y, z), direction.unit_vector()),
        )
