"""Native commands for authoring one sketch."""

from __future__ import annotations

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class SketchCreateCommand(Command):
    """Start an explicitly named sketch."""

    name: str
    plane: str | dict[str, object]
    frame: str | None = None
    project_edges: bool | None = None

    def to_dict(self) -> dict[str, object]:
        """Return the native sketch creation request."""
        params: dict[str, object] = {"name": self.name, "plane": self.plane}
        if self.frame is not None:
            params["frame"] = self.frame
        if self.project_edges is not None:
            params["project_edges"] = self.project_edges
        return {"command": "sketch.create", "params": params}


class SketchEntityCommand(Command):
    """Command that creates a known number of native sketch curves."""

    @property
    def curve_count(self) -> int:
        """Return the number of expected native curves."""
        raise NotImplementedError

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return semantic names for the curves this command creates."""
        return ()

    @property
    def continues_boundary(self) -> bool:
        """Whether this command extends the previous authored boundary."""
        return False

    @property
    def insert_before(self) -> str | None:
        """Return the existing semantic segment preceding which to insert."""
        return None

    def bind_curves(self, bindings: dict[str, str]) -> SketchEntityCommand:
        """Bind observed curve identities, if required."""
        return self


@dataclass(frozen=True)
class SketchRectangleCommand(SketchEntityCommand):
    """Draw a centered rectangle in the active sketch."""

    curve_count = 4
    center: tuple[float, float]
    corner: tuple[float, float]

    def to_dict(self) -> dict[str, object]:
        """Return native rectangle coordinates."""
        return {
            "command": "sketch.rectangle.center",
            "params": {"center": list(self.center), "corner": list(self.corner)},
        }


@dataclass(frozen=True)
class SketchCircleCommand(SketchEntityCommand):
    """Draw a circle in the active sketch."""

    curve_count = 1
    center: tuple[float, float]
    diameter: float

    def to_dict(self) -> dict[str, object]:
        """Return native circle geometry."""
        return {
            "command": "sketch.circle.center",
            "params": {"center": list(self.center), "diameter": self.diameter},
        }


@dataclass(frozen=True)
class SketchPolylineCommand(SketchEntityCommand):
    """Draw one entire closed contour with ordered semantic names."""

    points: tuple[tuple[float, float], ...]
    names: tuple[str, ...]

    @property
    def curve_count(self) -> int:
        """Return the number of expected native boundary curves."""
        return len(self.points)

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return ordered authored names."""
        return self.names

    def to_dict(self) -> dict[str, object]:
        """Return a single native polyline request."""
        return {
            "command": "sketch.line",
            "params": {"points": [list(p) for p in self.points], "closed": True},
        }


@dataclass(frozen=True)
class SketchFilletCommand(SketchEntityCommand):
    """Round one theoretical corner between observed adjacent curves."""

    curve_count = 1
    incoming: str
    outgoing: str
    name: str
    radius: float
    a: str | None = None
    b: str | None = None

    @property
    def semantic_names(self) -> tuple[str, ...]:
        """Return the generated arc's semantic name."""
        return (self.name,)

    @property
    def continues_boundary(self) -> bool:
        """Extend the existing contour rather than create a separate one."""
        return True

    @property
    def insert_before(self) -> str:
        """Insert the new arc immediately before the outgoing segment."""
        return self.outgoing

    def bind_curves(self, bindings: dict[str, str]) -> SketchFilletCommand:
        """Bind both adjacent segments from actual native responses."""
        return replace(self, a=bindings[self.incoming], b=bindings[self.outgoing])

    def to_dict(self) -> dict[str, object]:
        """Return one native independent-radius fillet request."""
        if self.a is None or self.b is None:
            raise ValueError("Fillet requires observed native curves.")
        return {
            "command": "sketch.fillet",
            "params": {"a": self.a, "b": self.b, "radius": self.radius},
        }


@dataclass(frozen=True)
class SketchFinishCommand(Command):
    """Finish the active sketch without making a solid."""

    def to_dict(self) -> dict[str, object]:
        """Return the native finish request."""
        return {"command": "sketch.finish", "params": {}}
