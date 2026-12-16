"""Native extrusion with explicit observed sketch and curve inputs."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class ExtrudeCommand(Command):
    """Extrude selected authored profiles in one native feature."""

    distance: float | str | None
    direction: str
    distance2: float | str | None = None
    sketch: int | None = None
    profiles: tuple[tuple[str, ...], ...] = ()
    body_name: str | None = None
    operation: str = "new"
    target: str | None = None
    through_all: bool = False
    all_profiles: bool = False
    points: tuple[tuple[float, float], ...] = ()
    taper: float | str = 0
    targets: tuple[str, ...] = ()
    through_all2: bool = False
    to_next: bool = False
    to_plane: int | str | None = None
    to_plane2: int | str | None = None
    from_plane: int | str | None = None
    to_offset: float | str = 0
    to_offset2: float | str = 0
    start_offset: float | str = 0

    def bind(self, target: str | None, tool: str | None) -> "ExtrudeCommand":
        """Bind an explicit observed target for an attached Boolean."""
        if (
            self.targets
            or tool is not None
            or (self.operation == "new") != (target is None)
        ):
            raise ValueError("Invalid native extrusion target.")
        return replace(self, target=target)

    def bind_targets(self, targets: tuple[str, ...]) -> "ExtrudeCommand":
        """Bind an explicit fixed set for one finite material cut."""
        if self.targets or not self._valid_targets(targets):
            raise ValueError("Invalid fixed extrusion targets.")
        return replace(self, targets=targets)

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
            "direction": self.direction,
            "operation": self.operation,
        }
        if self.distance is not None:
            params["distance"] = self.distance
        if self.through_all:
            params["through_all"] = True
        if self.through_all2:
            params["through_all2"] = True
        if self.to_next:
            params["to_next"] = True
        for key, plane in (
            ("to", self.to_plane),
            ("to2", self.to_plane2),
            ("from", self.from_plane),
        ):
            if plane is not None:
                params[key] = {"plane": plane}
        if self.to_offset != 0:
            params["to_offset"] = self.to_offset
        if self.to_offset2 != 0:
            params["to_offset2"] = self.to_offset2
        if self.start_offset != 0:
            params["start_offset"] = self.start_offset
        if self.targets:
            if not self._valid_targets(self.targets):
                raise ValueError("Invalid fixed extrusion targets.")
            params["targets"] = list(self.targets)
        elif self.target is not None:
            params["targets"] = [self.target]
        if self.body_name is not None:
            params["body_name"] = self.body_name
        if self.distance2 is not None:
            params["distance2"] = self.distance2
        if self.taper != 0:
            params["taper"] = self.taper
        if (
            sum(
                bool(value) for value in (self.all_profiles, self.profiles, self.points)
            )
            > 1
        ):
            raise ValueError("Profile selection modes are mutually exclusive.")
        if self.all_profiles:
            params["profiles"] = "all"
        elif self.points:
            params["profiles"] = [{"point": list(point)} for point in self.points]
        elif self.profiles:
            params["profiles"] = [
                {"curves": list(boundary)} for boundary in self.profiles
            ]
        return {"command": "solid.extrude", "params": params}

    def _valid_targets(self, targets: tuple[str, ...]) -> bool:
        return (
            self.operation == "cut"
            and self.target is None
            and self.body_name is None
            and not self.through_all
            and not self.through_all2
            and not self.to_next
            and self.to_plane is None
            and self.to_plane2 is None
            and self.from_plane is None
            and self.start_offset == 0
            and self.distance is not None
            and len(targets) >= 2
            and all(isinstance(name, str) and name for name in targets)
            and len(set(targets)) == len(targets)
        )
