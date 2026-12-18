"""Neutral planar profile interface and shared coordinate invariants."""

import math
from abc import abstractmethod
from typing import Literal, Self

from cbpf.ir.operations.history import AuthoredOperationIR, OperandCollection
from cbpf.ir.scalar import ScalarIR, add_scalar, scalar_value
from cbpf.shared.diagnostics import ForgeError


class ProfileIR(AuthoredOperationIR):
    """Base for immutable planar material expressions."""

    def operands(self) -> OperandCollection:
        """Primitive planar creation has no earlier material operands."""
        return OperandCollection()

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Serialize the authored expression."""


class SketchEntityIR(ProfileIR):
    """Positioned closed entity with immutable local geometry."""

    @property
    @abstractmethod
    def position(self) -> tuple[float | ScalarIR, float | ScalarIR]:
        """Expose the concrete entity's authored local coordinates."""
        ...

    @abstractmethod
    def with_position(
        self, position: tuple[float | ScalarIR, float | ScalarIR]
    ) -> Self:
        """Reconstruct this concrete immutable entity at an absolute XY position."""
        ...

    def solver_curve_kind(self) -> Literal["line", "circle", "arc", "unsupported"]:
        """Classify a curve for the existing sketch relationship scope."""
        return "unsupported"

    def solver_seed_values(self) -> tuple[float | ScalarIR, ...]:
        """Refuse entities outside the existing related-sketch seed scope."""
        raise invalid_solver_seed("Unsupported related sketch seed.")

    def translated(self, x: float | ScalarIR, y: float | ScalarIR) -> Self:
        """Translate symbolically through the common immutable entity contract."""
        px, py = self.position
        return self.with_position((add_scalar(px, x), add_scalar(py, y)))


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


def validate_arc_points(
    start: tuple[float | ScalarIR, float | ScalarIR],
    end: tuple[float | ScalarIR, float | ScalarIR],
    through: tuple[float | ScalarIR, float | ScalarIR],
) -> None:
    """Check the three defining points of an authored circular arc."""
    a, b, t = numeric_point(start), numeric_point(end), numeric_point(through)
    if t in (a, b):
        raise invalid_contour("Arc through point must differ from its endpoints.")
    x, y = a
    ex, ey = b
    tx, ty = t
    if (ex - x) * (ty - y) == (ey - y) * (tx - x):
        raise invalid_contour("Arc points must not be collinear.")


def validate_label(name: str) -> None:
    """Require a nonempty semantic label."""
    if not isinstance(name, str) or not name.strip():
        raise invalid_contour("Expected a nonempty contour name.")


def invalid_contour(message: str) -> ForgeError:
    """Construct the common contour invariant diagnostic."""
    return ForgeError("INVALID_CONTOUR", message, "model_definition")


def invalid_solver_seed(message: str) -> ForgeError:
    """Report unsupported authored geometry for a related sketch seed."""
    return ForgeError("INVALID_SKETCH_DIMENSION", message, "model_definition")
