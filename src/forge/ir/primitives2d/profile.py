"""Neutral planar profile interface and shared coordinate invariants."""

import math
from abc import ABC, abstractmethod

from forge.ir.scalar import ScalarIR, scalar_value
from forge.shared.diagnostics import ForgeError


class ProfileIR(ABC):
    """Base for immutable planar material expressions."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Serialize the authored expression."""


def numeric_point(
    point: tuple[float | ScalarIR, float | ScalarIR],
) -> tuple[float, float]:
    """Evaluate an authored point for initial invariant checks."""
    return scalar_value(point[0]), scalar_value(point[1])


def validate_position(
    position: tuple[float | ScalarIR, float | ScalarIR],
) -> None:
    """Require a finite two-dimensional authored coordinate."""
    if (
        not isinstance(position, tuple)
        or len(position) != 2
        or not all(
            isinstance(value, (int, float, ScalarIR))
            and not isinstance(value, bool)
            and math.isfinite(scalar_value(value))
            for value in position
        )
    ):
        raise ForgeError(
            "INVALID_TRANSLATION", "Expected finite XY position.", "model_definition"
        )


def validate_label(name: str) -> None:
    """Require a nonempty semantic label."""
    if not isinstance(name, str) or not name.strip():
        raise invalid_contour("Expected a nonempty contour name.")


def invalid_contour(message: str) -> ForgeError:
    """Construct the common contour invariant diagnostic."""
    return ForgeError("INVALID_CONTOUR", message, "model_definition")
