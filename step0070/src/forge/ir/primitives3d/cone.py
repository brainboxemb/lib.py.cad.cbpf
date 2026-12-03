"""Neutral cone and frustum intent and exact oriented support intervals."""

import math
from dataclasses import dataclass

from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.primitives3d.primitive import PrimitiveGeometryIR, ScalarXYZ
from forge.ir.scalar import (
    FunctionIR,
    LiteralIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_scalar,
)
from forge.shared.diagnostics import ForgeError, invalid_dimension
from forge.shared.geometry import Axis, Vector
from forge.shared.geometry.frame import Frame

Scalar = float | ScalarIR


@dataclass(frozen=True)
class ConeIR(PrimitiveGeometryIR):
    """An axial cone or frustum with a positive base and nonnegative top."""

    diameter: Scalar
    height: Scalar
    top_diameter: Scalar = 0
    axis: Axis | Vector | str = Axis.Z

    def __post_init__(self) -> None:
        """Validate authored dimensions and axis without freezing dependencies."""
        object.__setattr__(
            self, "diameter", positive_scalar_dimension(self.diameter, "d")
        )
        object.__setattr__(self, "height", positive_scalar_dimension(self.height, "h"))
        top = scalar_value(self.top_diameter)
        if isinstance(top, bool) or not isinstance(top, (int, float)):
            raise invalid_dimension("top_d", "a number")
        if not math.isfinite(top) or top < 0:
            raise invalid_dimension("top_d", "finite and nonnegative")
        axis = self.axis
        if not isinstance(axis, Vector):
            try:
                axis = Axis(axis)
            except (TypeError, ValueError) as error:
                raise ForgeError(
                    "INVALID_AXIS",
                    "Expected Axis.X/Y/Z or Vector.",
                    "model_definition",
                ) from error
        axis.unit_vector()
        object.__setattr__(self, "axis", axis)

    def support_intervals(
        self,
    ) -> tuple[tuple[Scalar, Scalar], tuple[Scalar, Scalar], tuple[Scalar, Scalar]]:
        """Return world coordinate bounds relative to the native base center."""
        axis = self.axis
        if isinstance(axis, str):
            axis = Axis(axis)
        x, y, z = axis.unit_vector()
        return (
            self._interval(x, math.hypot(y, z)),
            self._interval(y, math.hypot(x, z)),
            self._interval(z, math.hypot(x, y)),
        )

    def bounds_midpoint(self) -> tuple[Scalar, Scalar, Scalar]:
        """Return the bounds midpoint relative to the base center."""
        x, y, z = self.support_intervals()
        return (
            scale_scalar(add_scalar(*x), 0.5),
            scale_scalar(add_scalar(*y), 0.5),
            scale_scalar(add_scalar(*z), 0.5),
        )

    def half_extents(self) -> ScalarXYZ:
        """Return half the exact oriented support intervals."""
        x, y, z = self.support_intervals()
        return (
            scale_scalar(add_scalar(x[1], scale_scalar(x[0], -1)), 0.5),
            scale_scalar(add_scalar(y[1], scale_scalar(y[0], -1)), 0.5),
            scale_scalar(add_scalar(z[1], scale_scalar(z[0], -1)), 0.5),
        )

    def orientation_frame(self) -> Frame:
        """Return the authored axial orientation."""
        axis = Axis(self.axis) if isinstance(self.axis, str) else self.axis
        return Frame.from_axis((0, 0, 0), axis.unit_vector())

    def to_dict(self) -> dict[str, object]:
        """Serialize the authored geometry without numeric substitution."""
        axis = self.axis
        return {
            "type": "cone",
            "diameter": dimension_dict(self.diameter),
            "height": dimension_dict(self.height),
            "top_diameter": dimension_dict(self.top_diameter),
            "axis": [axis.x, axis.y, axis.z] if isinstance(axis, Vector) else axis,
        }

    def _interval(self, direction: float, radial: float) -> tuple[Scalar, Scalar]:
        # At each end the support is a disk. Every intermediate disk is
        # a linear interpolation, so the extrema occur at one of the ends.
        base = scale_scalar(self.diameter, radial / 2)
        top = scale_scalar(self.top_diameter, radial / 2)
        axial = scale_scalar(self.height, direction)
        return (
            _extreme(
                "min", scale_scalar(base, -1), add_scalar(axial, scale_scalar(top, -1))
            ),
            _extreme("max", base, add_scalar(axial, top)),
        )


def _extreme(kind: str, a: Scalar, b: Scalar) -> Scalar:
    if not isinstance(a, ScalarIR) and not isinstance(b, ScalarIR):
        return min(a, b) if kind == "min" else max(a, b)
    left = a if isinstance(a, ScalarIR) else LiteralIR(a)
    right = b if isinstance(b, ScalarIR) else LiteralIR(b)
    if kind == "min":
        return FunctionIR("min", (left, right))
    return FunctionIR("max", (left, right))
