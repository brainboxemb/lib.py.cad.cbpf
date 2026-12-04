"""Common authored contour name inspection."""

from forge.frontend.primitives2d.shape import Shape2D
from forge.ir.sketch import ContourIR, ProfileMoveIR


class Contour2D(Shape2D):
    """Closed contour with backend-independent semantic names."""

    def segment_names(self) -> tuple[str, ...]:
        """Return authored segment names in boundary order."""
        return self._contour().segment_names()

    def vertex_names(self) -> tuple[str, ...]:
        """Return theoretical vertex names in authoring order."""
        return tuple(v.name for v in self._contour().vertices)

    def _contour(self) -> ContourIR:
        entity = self._entity
        while isinstance(entity, ProfileMoveIR):
            entity = entity.source
        assert isinstance(entity, ContourIR)
        return entity
