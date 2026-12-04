"""Typed interface for one authored 2D entity."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from forge.backend.solidcraft.commands.sketch import SketchEntityCommand

T = TypeVar("T")


class EntityTranslator(Generic[T], ABC):
    """Translate a local entity without managing the sketch lifecycle."""

    geometry_type: type[T]

    @abstractmethod
    def translate(
        self, entity: T
    ) -> SketchEntityCommand | tuple[SketchEntityCommand, ...]:
        """Return ordered native entity commands for the active sketch."""
