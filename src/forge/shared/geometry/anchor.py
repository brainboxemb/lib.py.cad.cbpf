"""Named selectors for the bounds of oriented geometry."""

from __future__ import annotations

from enum import Enum

from forge.shared.diagnostics import ForgeError


class Anchor(str, Enum):
    """Select the minimum, midpoint or maximum independently on each XYZ axis."""

    CENTER = "center"
    LEFT = "left"
    RIGHT = "right"
    BOTTOM = "bottom"
    BOTTOM_LEFT = "bottom_left"
    BOTTOM_RIGHT = "bottom_right"
    TOP = "top"
    TOP_LEFT = "top_left"
    TOP_RIGHT = "top_right"
    FRONT = "front"
    FRONT_LEFT = "front_left"
    FRONT_RIGHT = "front_right"
    FRONT_BOTTOM = "front_bottom"
    FRONT_BOTTOM_LEFT = "front_bottom_left"
    FRONT_BOTTOM_RIGHT = "front_bottom_right"
    FRONT_TOP = "front_top"
    FRONT_TOP_LEFT = "front_top_left"
    FRONT_TOP_RIGHT = "front_top_right"
    BACK = "back"
    BACK_LEFT = "back_left"
    BACK_RIGHT = "back_right"
    BACK_BOTTOM = "back_bottom"
    BACK_BOTTOM_LEFT = "back_bottom_left"
    BACK_BOTTOM_RIGHT = "back_bottom_right"
    BACK_TOP = "back_top"
    BACK_TOP_LEFT = "back_top_left"
    BACK_TOP_RIGHT = "back_top_right"
    UP = TOP
    DOWN = BOTTOM

    @property
    def vector(self) -> tuple[int, int, int]:
        """Return the signed XYZ selectors, not a displacement in millimeters."""
        parts = self.name.split("_")
        return (
            int("RIGHT" in parts) - int("LEFT" in parts),
            int("BACK" in parts) - int("FRONT" in parts),
            int("TOP" in parts) - int("BOTTOM" in parts),
        )

    def __add__(self, other: object) -> Anchor:
        """Combine selectors on distinct axes, rejecting repeated selections."""
        if not isinstance(other, Anchor):
            raise ForgeError(
                "INVALID_ANCHOR", "Expected an Anchor.", "model_definition"
            )
        ax, ay, az = self.vector
        bx, by, bz = other.vector
        if (ax and bx) or (ay and by) or (az and bz):
            raise ForgeError(
                "INVALID_ANCHOR",
                "Cannot select the same anchor axis twice.",
                "model_definition",
            )
        combined = (ax + bx, ay + by, az + bz)
        return next(anchor for anchor in Anchor if anchor.vector == combined)
