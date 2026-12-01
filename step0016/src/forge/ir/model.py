"""Backend-neutral model root."""

from dataclasses import dataclass

from forge.ir.component import ComponentIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR


@dataclass(frozen=True)
class ModelIR:
    """Ordered immutable collection of model geometry.

    Attributes:
        objects: Geometry definitions in declaration order.
    """

    objects: tuple[ShapeIR | SketchIR | ProfileIR | ComponentIR, ...]

    def to_dict(self) -> dict[str, object]:
        """Return inspection data without concrete geometry dispatch."""
        return {
            "type": "model",
            "objects": [obj.to_dict() for obj in self.objects],
        }
