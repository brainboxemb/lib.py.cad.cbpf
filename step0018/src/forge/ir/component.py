"""Backend-neutral component definition with independent local solids."""

from __future__ import annotations

from dataclasses import dataclass

from forge.ir.shape import ShapeIR
from forge.shared.geometry.vector import Vector
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ComponentIR:
    """A local solid definition with one implicit identity occurrence."""

    name: str
    objects: tuple[ShapeIR, ...]

    def __post_init__(self) -> None:
        """Validate the limited first component contract."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_COMPONENT_NAME",
                "Expected a nonempty name.",
                "model_definition",
            )
        if not self.objects or not all(
            isinstance(obj, ShapeIR) for obj in self.objects
        ):
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "A component must contain at least one solid root.",
                "model_definition",
            )

    def to_dict(self) -> dict[str, object]:
        """Return the definition without native identities."""
        return {
            "type": "component",
            "name": self.name,
            "objects": [obj.to_dict() for obj in self.objects],
        }


@dataclass(frozen=True)
class OccurrenceIR:
    """Linked copy referring to an earlier definition or occurrence."""

    source: ComponentIR | OccurrenceIR

    def to_dict(self, source_index: int) -> dict[str, object]:
        """Serialize a model-local source reference, not a native ID."""
        return {"type": "occurrence", "source": source_index}


@dataclass(frozen=True)
class PlacementIR:
    """An ordered rigid placement action, not a component definition."""

    target: ComponentIR | OccurrenceIR
    operation: str
    xyz: tuple[float, float, float]
    rotation: tuple[float, float, float] | None = None

    def __post_init__(self) -> None:
        """Validate semantic action and finite coordinates."""
        if (
            not isinstance(self.target, (ComponentIR, OccurrenceIR))
            or self.operation not in {"move", "rotate", "at"}
            or (self.rotation is not None and self.operation != "at")
        ):
            raise ForgeError(
                "INVALID_PLACEMENT", "Invalid placement action.", "model_definition"
            )
        for values in (self.xyz, self.rotation):
            if values is not None:
                if not isinstance(values, tuple) or len(values) != 3:
                    raise ForgeError(
                        "INVALID_PLACEMENT", "Expected XYZ tuple.", "model_definition"
                    )
                Vector(*values)

    def to_dict(self, target_index: int) -> dict[str, object]:
        """Serialize target reference and ordered operation."""
        result: dict[str, object] = {
            "type": "placement",
            "target": target_index,
            "operation": self.operation,
            "xyz": list(self.xyz),
        }
        if self.rotation is not None:
            result["rotation"] = list(self.rotation)
        return result
