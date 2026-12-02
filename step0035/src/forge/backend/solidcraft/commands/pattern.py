"""Native body or feature patterns with observed identity binding."""

from dataclasses import dataclass, replace

from forge.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class PatternCommand(Command):
    """Pattern quantities plus a source resolved only during execution."""

    kind: str
    params: dict[str, object]
    count: int
    feature_source: int | None = None
    body: str | None = None
    feature: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "PatternCommand":
        """Bind the observed source body."""
        if target is None or tool is not None:
            raise ValueError("Expected one source body.")
        return replace(self, body=target)

    def bind_feature(self, name: str) -> "PatternCommand":
        """Bind the observed native feature name."""
        return replace(self, feature=name)

    def to_dict(self) -> dict[str, object]:
        """Serialize the native pattern operation."""
        if self.body is None or (
            self.feature_source is not None and self.feature is None
        ):
            raise ValueError("Missing observed pattern source.")
        source = (
            {"bodies": [self.body]}
            if self.feature is None
            else {"features": [self.feature]}
        )
        return {
            "command": "solid.pattern." + self.kind,
            "params": {**self.params, **source},
        }
