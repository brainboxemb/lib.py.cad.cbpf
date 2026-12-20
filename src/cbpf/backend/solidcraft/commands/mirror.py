"""Native body reflection and timeline removal commands."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import BodyCommand, Command, ResultRole
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.shared.geometry import Plane


@dataclass(frozen=True)
class MirrorCommand(BodyCommand):
    """Reflect one observed body without combining it with the original."""

    preserves_target_result = True

    plane: Plane | ConstructionPlaneIR | int
    body_name: str | None = None
    result_name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the source body identity."""
        if tool is not None:
            raise ValueError("A mirror cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return a native independent body mirror operation."""
        if not self.body_name:
            raise ValueError("Native mirror source has not been bound.")
        if isinstance(self.plane, ConstructionPlaneIR):
            raise ValueError("Native construction plane has not been bound.")
        params: dict[str, object] = {
            "bodies": [self.body_name],
            "plane": self.plane.value if isinstance(self.plane, Plane) else self.plane,
            "combine": False,
        }
        if self.result_name is not None:
            params["body_name"] = self.result_name
        return {"command": "solid.mirror", "params": params}


@dataclass(frozen=True)
class FeatureMirrorCommand(Command):
    """Reflect observed applied features without creating an independent body."""

    plane: Plane | ConstructionPlaneIR | int
    feature_sources: tuple[int, ...]
    body: str | None = None
    features: tuple[str, ...] = ()
    empty_source: bool = False

    def bind(self, target: str | None, tool: str | None) -> "FeatureMirrorCommand":
        """Bind the exact live receiver for response validation."""
        if target is None or tool is not None:
            raise ValueError("Expected one source body.")
        return replace(self, body=target)

    def bind_features(self, names: tuple[str, ...]) -> "FeatureMirrorCommand":
        """Bind the ordered distinct observed feature names."""
        if (
            not names
            or len(names) != len(self.feature_sources)
            or len(set(names)) != len(names)
        ):
            raise ValueError("Invalid observed mirror features.")
        return replace(self, features=names)

    def to_dict(self) -> dict[str, object]:
        """Send feature mode only; the body is not an engine mirror source."""
        if (
            not self.body
            or not self.features
            or len(self.features) != len(self.feature_sources)
        ):
            raise ValueError("Missing observed mirror source.")
        if isinstance(self.plane, ConstructionPlaneIR):
            raise ValueError("Native construction plane has not been bound.")
        return {
            "command": "solid.mirror",
            "params": {
                "features": list(self.features),
                "plane": self.plane.value
                if isinstance(self.plane, Plane)
                else self.plane,
            },
        }


@dataclass(frozen=True)
class RemoveCommand(BodyCommand):
    """Remove a body from the timeline without deleting its history."""

    body_name: str | None = None

    @property
    def result_role(self) -> ResultRole:
        """Return the planned material result."""
        return "none"

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the source body to remove."""
        if tool is not None:
            raise ValueError("A remove cannot consume a tool.")
        return replace(self, body_name=target) if target is not None else self

    def to_dict(self) -> dict[str, object]:
        """Return the native timeline removal operation."""
        if not self.body_name:
            raise ValueError("Native removal source has not been bound.")
        return {
            "command": "solid.remove",
            "params": {"bodies": [self.body_name]},
        }
