"""Native hole command with receiver binding at execution."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class HoleCommand(Command):
    """Drill one native body from an authored entry point."""

    position: tuple[float | str, float | str, float | str]
    direction: XYZ | None
    diameter: float | str | None
    depth: float | str | None = None
    body: str | None = None
    options: tuple[tuple[str, object], ...] = ()
    sketch: int | None = None
    point: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "HoleCommand":
        """Bind the one live receiver; no independent tool body exists."""
        if target is None or tool is not None:
            raise ValueError("Expected one target body.")
        return replace(self, body=target)

    def bind_point(self, sketch: int, point: str) -> "HoleCommand":
        """Use the observed point in an attached native sketch."""
        return replace(self, sketch=sketch, point=point)

    def to_dict(self) -> dict[str, object]:
        """Omit depth for native through-all drilling."""
        if self.body is None:
            raise ValueError("Missing target body.")
        params: dict[str, object] = {"targets": [self.body]}
        if self.sketch is None:
            params["position"] = list(self.position)
        else:
            if self.point is None:
                raise ValueError("Missing observed sketch point.")
            params.update(sketch=self.sketch, points=[self.point], single=True)
        if self.direction is not None:
            params["direction"] = list(self.direction)
        if self.diameter is not None:
            params["diameter"] = self.diameter
        params.update(self.options)
        if self.depth is not None:
            params["depth"] = self.depth
        return {"command": "solid.hole", "params": params}


@dataclass(frozen=True)
class HolePointCommand(Command):
    """Draw a sketch point without constructing a material profile."""

    position: tuple[float | str, float | str]

    def to_dict(self) -> dict[str, object]:
        """Return the native sketch point request."""
        return {"command": "sketch.point", "params": {"point": list(self.position)}}
