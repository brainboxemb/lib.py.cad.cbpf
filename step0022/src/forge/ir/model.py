"""Backend-neutral model root."""

from dataclasses import dataclass

from forge.ir.component import (
    ComponentIR,
    OccurrenceIR,
    PlacementIR,
    owner_dict,
    validate_owner,
)
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR


@dataclass(frozen=True)
class ModelIR:
    """Ordered immutable collection of model geometry and placement actions."""

    objects: tuple[
        ShapeIR | SketchIR | ProfileIR | ComponentIR | OccurrenceIR | PlacementIR, ...
    ]

    def __post_init__(self) -> None:
        """Validate local identities recursively before execution."""
        validate_owner(self.objects)

    def to_dict(self) -> dict[str, object]:
        """Return inspection data with owner-local references."""
        return {"type": "model", "objects": owner_dict(self.objects)}
