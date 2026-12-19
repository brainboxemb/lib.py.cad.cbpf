"""Backend-neutral geometry contracts, independent of operations."""

from abc import ABC, abstractmethod


class ShapeIR(ABC):
    """Common contract for authored geometry in any dimension."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Serialize the authored geometry definition."""
        ...


class Shape2DIR(ShapeIR):
    """A planar geometry definition, not necessarily a material profile."""

    @abstractmethod
    def is_profile_expression(self) -> bool:
        """Identify a material expression without evaluating CAD geometry."""
        ...
