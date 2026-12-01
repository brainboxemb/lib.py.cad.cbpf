"""Normalize public rotation call forms without choosing execution semantics."""

from typing import TypeVar

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis


T = TypeVar("T")


def rotation_arguments(
    axis: Axis | None,
    angle: T | None,
    *,
    x: T | None,
    y: T | None,
    z: T | None,
) -> tuple[T | int, T | int, T | int]:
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
