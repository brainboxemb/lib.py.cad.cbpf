"""Bind sketch copy commands to observed source curves."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command
from forge.backend.solidcraft.sketch_grid import GridBinding
from forge.ir.sketch_pattern import PatternSourceIR


@dataclass(frozen=True)
class SketchPatternCommand(Command):
    """Native pattern command with owner-local source until execution."""

    kind: str
    source: PatternSourceIR
    params: dict[str, object]
    copies: int
    entities: tuple[str, ...] = ()
    grid: GridBinding | None = None

    def bind_source(
        self, boundaries: list[list[str]], patterns: list[tuple[str, ...]]
    ) -> "SketchPatternCommand":
        """Resolve the actual curves of the source, including prior copies."""
        source = (
            patterns[self.source.index]
            if self.source.pattern
            else tuple(boundaries[self.source.index])
        )
        if not source:
            raise ValueError("Missing observed pattern source curves.")
        return replace(self, entities=source)

    def to_dict(self) -> dict[str, object]:
        """Emit the native operation with the observed source."""
        if not self.entities:
            raise ValueError("Native pattern source is not bound.")
        return {
            "command": self.kind,
            "params": {"entities": list(self.entities), **self.params},
        }


@dataclass(frozen=True)
class SketchConstructionCommand(Command):
    """Set observed generated curves to construction, without deleting them."""

    curves: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        """Return the native construction toggle request."""
        return {
            "command": "sketch.construction",
            "params": {"curves": list(self.curves), "value": True},
        }
