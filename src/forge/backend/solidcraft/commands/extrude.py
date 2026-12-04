"""Native extrusion with explicit observed sketch and curve inputs."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class ExtrudeCommand(Command):
    """Extrude selected authored profiles in one native feature."""

    distance: float
    direction: str
    distance2: float | None = None
    sketch: int | None = None
    profiles: tuple[tuple[str, ...], ...] = ()
    body_name: str | None = None

    def bind_sketch(
        self, identity: int, profiles: tuple[tuple[str, ...], ...]
    ) -> "ExtrudeCommand":
        """Bind the sketch ID and observed boundary identities."""
        return replace(self, sketch=identity, profiles=profiles)

    def to_dict(self) -> dict[str, object]:
        """Emit native extent and actual sketch reference."""
        if self.sketch is None:
            raise ValueError("Native sketch has not been bound.")
        params: dict[str, object] = {
            "sketch": self.sketch,
            "distance": self.distance,
            "direction": self.direction,
            "operation": "new",
        }
        if self.body_name is not None:
            params["body_name"] = self.body_name
        if self.distance2 is not None:
            params["distance2"] = self.distance2
        if self.profiles:
            params["profiles"] = [
                {"curves": list(boundary)} for boundary in self.profiles
            ]
        return {"command": "solid.extrude", "params": params}
