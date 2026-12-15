"""Oriented material retention relative to a partition plane."""

from enum import Enum


class Keep(str, Enum):
    """Retain both sides or one oriented half-space of a partition."""

    POSITIVE = "positive"
    NEGATIVE = "negative"
    BOTH = "both"
