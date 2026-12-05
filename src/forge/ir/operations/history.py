"""Backend-neutral authored operation relationships."""

from enum import Enum


class Relation(str, Enum):
    """Distinguish material application from other receiver relationships."""

    JOIN = "join"
    CUT = "cut"
    INTERSECT = "intersect"
    MODIFIER = "modifier"
    TRANSFORM = "transform"
    PATTERN = "pattern"
    COPY = "copy"
    MIRROR = "mirror"
    ATTACH = "attach"
    ALIGN = "align"
