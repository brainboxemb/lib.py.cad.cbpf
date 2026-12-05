"""Author-selected geometric representation of a component."""

from enum import Enum


class RenderDetail(str, Enum):
    """Select basic or detailed geometry as implemented by the model author."""

    BASIC = "basic"
    DETAILED = "detailed"
