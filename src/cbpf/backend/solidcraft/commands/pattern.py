"""Native body or feature patterns with observed identity binding."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class OccurrencePatternCommand(Command):
    """Repeat an exact observed root occurrence, not a material operand."""

    source: int
    count: float | str
    spacing: float | str
    direction: tuple[float, float, float]

    def to_dict(self) -> dict[str, object]:
        """Bind the exact root path to one managed SolidCraft pattern."""
        return {
            "command": "solid.pattern.rectangular",
            "params": {
                "occurrences": [[self.source]],
                **rectangular_row_fields(self.count, self.spacing),
                "dir1": list(self.direction),
            },
        }


@dataclass(frozen=True)
class PatternCommand(Command):
    """Pattern quantities plus a source resolved only during execution."""

    kind: str
    params: dict[str, object]
    count: int
    feature_sources: tuple[int, ...] = ()
    body: str | None = None
    features: tuple[str, ...] = ()
    complete_set: bool = False
    members: tuple[str, ...] = ()

    def bind(self, target: str | None, tool: str | None) -> "PatternCommand":
        """Bind the observed source body."""
        if self.complete_set or target is None or tool is not None:
            raise ValueError("Expected one source body.")
        return replace(self, body=target)

    def bind_set(self, members: tuple[str, ...]) -> "PatternCommand":
        """Bind all members for effect validation, not for wire selection."""
        if (
            not self.complete_set
            or not members
            or len(set(members)) != len(members)
            or len(self.feature_sources) != 1
        ):
            raise ValueError("Expected one complete body set and its producer.")
        return replace(self, members=members)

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
        if self.complete_set:
            if (
                not self.members
                or self.body is not None
                or len(set(self.members)) != len(self.members)
                or len(self.feature_sources) != 1
                or len(self.features) != 1
            ):
                raise ValueError("Missing complete-set pattern source.")
        elif self.body is None or len(self.features) != len(self.feature_sources):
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


def rectangular_row_fields(
    count: float | str,
    spacing: float | str | None,
    extent: float | str | None = None,
    *,
    sketch: bool = False,
) -> dict[str, object]:
    """Serialize shared first-axis quantities without choosing the source binding."""
    if (spacing is None) == (extent is None):
        raise ValueError("Expected exactly one row distance.")
    result: dict[str, object] = {"count" if sketch else "count1": count}
    if extent is None:
        result["spacing" if sketch else "spacing1"] = spacing
    else:
        result.update(distance1="count_extent", extent1=extent)
    return result
