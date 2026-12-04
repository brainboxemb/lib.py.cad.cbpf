"""Native body or feature patterns with observed identity binding."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class PatternCommand(Command):
    """Pattern quantities plus a source resolved only during execution."""

    kind: str
    params: dict[str, object]
    count: int
    feature_sources: tuple[int, ...] = ()
    body: str | None = None
    features: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "PatternCommand":
        """Bind the observed source body."""
        if target is None or tool is not None:
            raise ValueError("Expected one source body.")
        return replace(self, body=target)

    def bind_features(self, names: tuple[str, ...]) -> "PatternCommand":
        """Bind the ordered, distinct native feature names."""
        if (
            not names
            or len(names) != len(self.feature_sources)
            or len(set(names)) != len(names)
        ):
            raise ValueError("Invalid observed pattern features.")
        return replace(self, features=names)

    def bind_path(self, sketch: int, curves: tuple[str, ...]) -> "PatternCommand":
        """Bind ordered observed curve identities from the authored path."""
        if self.kind != "path" or not curves or len(set(curves)) != len(curves):
            raise ValueError("Invalid native path source.")
        return replace(
            self, params={**self.params, "path_sketch": sketch, "path": list(curves)}
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize the native pattern operation."""
        if self.body is None or len(self.features) != len(self.feature_sources):
            raise ValueError("Missing observed pattern source.")
        if self.kind == "path" and "path" not in self.params:
            raise ValueError("Missing observed path curves.")
        source = (
            {"bodies": [self.body]}
            if not self.features
            else {"features": list(self.features)}
        )
        return {
            "command": "solid.pattern." + self.kind,
            "params": {**self.params, **source},
        }
