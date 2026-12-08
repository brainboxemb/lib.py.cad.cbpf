"""Explicit scalar compensation for manufactured mating dimensions."""

import math
from dataclasses import dataclass

from cbpf.cadmath import max as scalar_max
from cbpf.cadmath import min as scalar_min
from cbpf.frontend.parameters import Expression, Scalar
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True, init=False)
class Compensation:
    """Immutable signed correction per affected side, in canonical mm."""

    fixed: float
    relative: float
    minimum: float | None
    maximum: float | None

    def __init__(
        self,
        fixed: float = 0.0,
        relative: float = 0.0,
        minimum: float | None = None,
        maximum: float | None = None,
    ) -> None:
        """Define a reusable fixed, proportional and optionally bounded policy.

        Args:
            fixed: Fixed correction in mm per side.
            relative: Dimensionless fraction of the nominal size.
            minimum: Optional lower bound on the per-side correction in mm.
            maximum: Optional upper bound on the per-side correction in mm.
        """
        _validate_literal(fixed)
        _validate_literal(relative)
        if minimum is not None:
            _validate_literal(minimum)
        if maximum is not None:
            _validate_literal(maximum)
        if minimum is not None and maximum is not None and minimum > maximum:
            raise ForgeError(
                "INVALID_COMPENSATION", "Minimum exceeds maximum.", "model_definition"
            )
        object.__setattr__(self, "fixed", fixed)
        object.__setattr__(self, "relative", relative)
        object.__setattr__(self, "minimum", minimum)
        object.__setattr__(self, "maximum", maximum)

    def __call__(self, nominal: Scalar) -> Scalar:
        """Compute the signed per-side correction, retaining dependencies."""
        _validate_scalar(nominal)
        value: Scalar = self.fixed
        if self.relative != 0:
            value = nominal * self.relative
            if self.fixed != 0:
                value = self.fixed + value
        if self.minimum is not None:
            value = scalar_max(value, self.minimum)
        if self.maximum is not None:
            value = scalar_min(value, self.maximum)
        _validate_scalar(value)
        return value


def grow(nominal: Scalar, corr: Compensation | Scalar, *, faces: int = 2) -> Scalar:
    """Add a signed per-side correction to an explicitly chosen dimension.

    Args:
        nominal: Original numeric or symbolic dimension.
        corr: Policy or explicit signed per-side correction.
        faces: One or two affected sides; two for an overall diameter or width.
    """
    return _adjust(nominal, corr, faces, grow=True)


def shrink(nominal: Scalar, corr: Compensation | Scalar, *, faces: int = 2) -> Scalar:
    """Subtract a signed per-side correction from a chosen dimension.

    Args:
        nominal: Original numeric or symbolic dimension.
        corr: Policy or explicit signed per-side correction.
        faces: One or two affected sides; two for an overall diameter or width.
    """
    return _adjust(nominal, corr, faces, grow=False)


def _adjust(
    nominal: Scalar, corr: Compensation | Scalar, faces: int, *, grow: bool
) -> Scalar:
    _validate_scalar(nominal)
    if type(faces) is not int or faces not in (1, 2):
        raise ForgeError(
            "INVALID_COMPENSATION", "faces must be 1 or 2.", "model_definition"
        )
    amount = corr(nominal) if isinstance(corr, Compensation) else corr
    _validate_scalar(amount)
    if not isinstance(amount, Expression) and amount == 0:
        return nominal
    delta = faces * amount
    result = nominal + delta if grow else nominal - delta
    _validate_scalar(result)
    return result


def _validate_scalar(value: Scalar) -> None:
    if isinstance(value, Expression):
        _validate_literal(value.ir.evaluate())
    else:
        _validate_literal(value)


def _validate_literal(value: float) -> None:
    try:
        valid = (
            not isinstance(value, bool)
            and isinstance(value, (int, float))
            and math.isfinite(value)
        )
    except OverflowError:
        valid = False
    if not valid:
        raise ForgeError(
            "INVALID_SCALAR", "Expected a finite number.", "model_definition"
        )
