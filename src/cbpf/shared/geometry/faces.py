"""Cardinal and explicit shell-relative planar surface selectors."""

from enum import Enum


class Faces(Enum):
    """Select a cardinal surface or exact shell source-face lineage."""

    TOP = "top"
    BOTTOM = "bottom"
    LEFT = "left"
    RIGHT = "right"
    FRONT = "front"
    BACK = "back"

    INNER_TOP = "inner_top"
    INNER_BOTTOM = "inner_bottom"
    INNER_LEFT = "inner_left"
    INNER_RIGHT = "inner_right"
    INNER_FRONT = "inner_front"
    INNER_BACK = "inner_back"

    OUTER_TOP = "outer_top"
    OUTER_BOTTOM = "outer_bottom"
    OUTER_LEFT = "outer_left"
    OUTER_RIGHT = "outer_right"
    OUTER_FRONT = "outer_front"
    OUTER_BACK = "outer_back"

    RIM_TOP = "rim_top"
    RIM_BOTTOM = "rim_bottom"
    RIM_LEFT = "rim_left"
    RIM_RIGHT = "rim_right"
    RIM_FRONT = "rim_front"
    RIM_BACK = "rim_back"


CARDINAL_FACES = (
    Faces.TOP,
    Faces.BOTTOM,
    Faces.LEFT,
    Faces.RIGHT,
    Faces.FRONT,
    Faces.BACK,
)


def shell_selector(selector: Faces) -> tuple[str, Faces] | None:
    """Return the shell role and original source cardinal, if applicable."""
    if selector in CARDINAL_FACES:
        return None
    role, cardinal = selector.value.split("_", 1)
    return role, Faces(cardinal)
