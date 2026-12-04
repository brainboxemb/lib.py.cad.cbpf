"""Backend-neutral model root."""

from dataclasses import dataclass

from forge.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ModelIR:
    """Ordered immutable collection of model geometry.

    Attributes:
        objects: Geometry definitions in declaration order.
    """

    objects: tuple[
        ShapeIR | SketchIR | ProfileIR | ComponentIR | OccurrenceIR | PlacementIR, ...
    ]

    def __post_init__(self) -> None:
        """Validate model-local occurrence dependencies by identity."""
        seen: set[int] = set()
        for obj in self.objects:
            if isinstance(obj, PlacementIR) and id(obj.target) not in seen:
                raise ForgeError(
                    "INVALID_PLACEMENT_TARGET",
                    "Placement must target an earlier model root.",
                    "model_definition",
                )
            if isinstance(obj, OccurrenceIR) and (
                not isinstance(obj.source, (ComponentIR, OccurrenceIR))
                or id(obj.source) not in seen
            ):
                raise ForgeError(
                    "INVALID_OCCURRENCE_SOURCE",
                    "An occurrence must refer to an earlier model root.",
                    "model_definition",
                )
            if isinstance(obj, (ComponentIR, OccurrenceIR)) and id(obj) in seen:
                raise ForgeError(
                    "INVALID_OCCURRENCE_SOURCE",
                    "A component or occurrence root cannot be repeated.",
                    "model_definition",
                )
            seen.add(id(obj))

    def to_dict(self) -> dict[str, object]:
        """Return inspection data without concrete geometry dispatch."""
        indices = {id(obj): index for index, obj in enumerate(self.objects)}
        return {
            "type": "model",
            "objects": [
                obj.to_dict(indices[id(obj.source)])
                if isinstance(obj, OccurrenceIR)
                else obj.to_dict(indices[id(obj.target)])
                if isinstance(obj, PlacementIR)
                else obj.to_dict()
                for obj in self.objects
            ],
        }
