"""Typed interface for translating one placed solid primitive."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from forge.backend.solidcraft.commands.command import BodyCommand
from forge.shared.geometry.frame import XYZ

T = TypeVar("T")


class PrimitiveTranslator(Generic[T], ABC):
    """Convert one primitive without knowing Boolean traversal or execution."""

    geometry_type: type[T]
    name: str

    @abstractmethod
    def translate(
        self, geometry: T, position: XYZ, operation: str, name: str | None
    ) -> BodyCommand:
        """Convert centered world placement to the native command convention.

        Args:
            geometry: The authored primitive dimensions and orientation.
            position: World center in millimeters.
            operation: Native new, join, cut or intersect intent.
            name: Requested new-body name; None defers binding to execution.

        Returns:
            A typed native command, not an executed body.
        """
