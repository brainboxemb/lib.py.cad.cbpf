"""Backend-neutral model root."""

from dataclasses import dataclass, field

from forge.ir.component import (
    ComponentIR,
    OccurrenceIR,
    PlacementIR,
    owner_dict,
    validate_owner,
)
from forge.ir.configuration import ConfigurationIR
from forge.ir.parameter import ParameterIR
from forge.ir.parameter_units import resolve_parameters
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR


@dataclass(frozen=True)
class ModelIR:
    """Ordered immutable collection of model geometry and placement actions."""

    objects: tuple[
        ShapeIR | SketchIR | ProfileIR | ComponentIR | OccurrenceIR | PlacementIR, ...
    ]

    configuration: ConfigurationIR | None = None

    parameters: tuple[ParameterIR, ...] = field(init=False, default=())

    def __post_init__(self) -> None:
        """Validate local identities recursively before execution."""
        validate_owner(self.objects)
        sources: dict[str, ParameterIR] = {}
        parameters = resolve_parameters(self.objects, sources=sources)
        object.__setattr__(self, "parameters", parameters)
        if self.configuration is not None:
            self.configuration.validate(self.objects, sources)

    def to_dict(self) -> dict[str, object]:
        """Return inspection data with owner-local references."""
        result: dict[str, object] = {
            "type": "model",
            "objects": owner_dict(self.objects),
        }
        if self.parameters:
            result["parameters"] = [
                parameter.to_dict() for parameter in self.parameters
            ]
        if self.configuration is not None:
            result["configuration"] = self.configuration.to_dict(self.objects)
        return result
