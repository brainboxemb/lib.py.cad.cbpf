"""Normalize public rotation call forms without choosing execution semantics."""

from typing import overload

from forge.frontend.parameters import Scalar
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis


@overload
def rotation_arguments(
    axis: Axis | None,
    angle: float | None,
    *,
    x: float | None,
    y: float | None,
    z: float | None,
) -> tuple[float, float, float]: ...


@overload
def rotation_arguments(
    axis: Axis | None,
    angle: Scalar | None,
    *,
    x: Scalar | None,
    y: Scalar | None,
    z: Scalar | None,
) -> tuple[Scalar, Scalar, Scalar]: ...


def rotation_arguments(
    axis: Axis | None,
    angle: Scalar | None,
    *,
    x: Scalar | None,
    y: Scalar | None,
    z: Scalar | None,
) -> tuple[Scalar, Scalar, Scalar]:
    """Normalize principal-axis or keyword XYZ degree arguments.

    Angle validation remains with the corresponding geometry or placement
    intent, preserving its existing diagnostic contract.
    """
    if axis is not None or angle is not None:
        if (
            not isinstance(axis, Axis)
            or angle is None
            or any(value is not None for value in (x, y, z))
        ):
            raise ForgeError(
                "INVALID_ROTATION",
                "Use axis and angle together, or keyword XYZ degrees.",
                "model_definition",
            )
        return (
            angle if axis is Axis.X else 0,
            angle if axis is Axis.Y else 0,
            angle if axis is Axis.Z else 0,
        )
    return (0 if x is None else x, 0 if y is None else y, 0 if z is None else z)
