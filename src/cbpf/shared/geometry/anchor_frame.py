"""Explicit component-local attachment frames."""

from __future__ import annotations

import math
from dataclasses import dataclass

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.frame import XYZ, Frame, cross, dot


@dataclass(frozen=True)
class AnchorFrame:
    """A fixed component-local origin, rotation axis Z and clocking axis X."""

    origin: XYZ
    z: XYZ
    x: XYZ

    def __post_init__(self) -> None:
        """Reject ambiguous, nonfinite or nonorthonormal frames."""
        for vector in (self.origin, self.z, self.x):
            if (
                not isinstance(vector, tuple)
                or len(vector) != 3
                or any(
                    type(value) not in (int, float) or not math.isfinite(value)
                    for value in vector
                )
            ):
                raise invalid_joint("Expected finite literal XYZ frame coordinates.")
        if (
            not math.isclose(dot(self.x, self.x), 1, abs_tol=1e-9)
            or not math.isclose(dot(self.z, self.z), 1, abs_tol=1e-9)
            or not math.isclose(dot(self.x, self.z), 0, abs_tol=1e-9)
        ):
            raise invalid_joint("AnchorFrame axes must be orthonormal.")

    def to_frame(self) -> Frame:
        """Use the shared right-handed Cartesian frame representation."""
        return Frame(self.origin, self.x, cross(self.z, self.x), self.z)

    def to_dict(self) -> dict[str, object]:
        """Serialize component-local coordinates, not native handles."""
        return {"origin": list(self.origin), "z": list(self.z), "x": list(self.x)}


def invalid_joint(message: str) -> ForgeError:
    """Report invalid authored relationship intent."""
    return ForgeError("INVALID_JOINT", message, "model_definition")
