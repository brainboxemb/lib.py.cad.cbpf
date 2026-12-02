"""Direction of extrusion relative to the authored sketch normal."""

from enum import Enum


class Direction(str, Enum):
    """Select positive, negative or symmetric total extent."""

    POSITIVE = "positive"
    NEGATIVE = "negative"
    BOTH = "both"
