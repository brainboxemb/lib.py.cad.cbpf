"""Backend-neutral component definition with independent local solids."""

from __future__ import annotations

from dataclasses import dataclass

from forge.ir.shape import ShapeIR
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
