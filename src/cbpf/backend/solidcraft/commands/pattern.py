"""Native body or feature patterns with observed identity binding."""

from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.command import (
    Command,
    ResultRole,
    TargetDemand,
)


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

    @property
    def result_role(self) -> ResultRole:
        """Whole-body repetition is terminal even at count one."""
        if self.complete_set or not self.feature_sources:
            return "terminal_pattern"
        return "single"

    @property
    def target_demand(self) -> TargetDemand:
        """Distinguish a complete result set from a scalar receiver."""
        return "complete_set" if self.complete_set else "single"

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
    count: float | str | None,
    spacing: float | str | None,
    extent: float | str | None = None,
    *,
    spacing_list: tuple[float | str, ...] | None = None,
    copy_at_end: bool = False,
    sketch: bool = False,
    axis: int = 1,
) -> dict[str, object]:
    """Serialize shared authored quantities without choosing the source binding."""
    count_key = "count" if sketch and axis == 1 else f"count{axis}"
    spacing_key = "spacing" if sketch and axis == 1 else f"spacing{axis}"
    if spacing_list is not None:
        if count is None or spacing is not None or extent is not None or copy_at_end:
            raise ValueError("Expected count and a spacing list.")
        return {
            count_key: count,
            f"distance{axis}": "count_list",
            f"spacing_list{axis}": list(spacing_list),
        }
    if count is None:
        if spacing is None or extent is None:
            raise ValueError("Expected spacing and extent when count is omitted.")
        result: dict[str, object] = {
            spacing_key: spacing,
            f"distance{axis}": "spacing_extent",
            f"extent{axis}": extent,
        }
        if copy_at_end:
            result[f"copy_at_end{axis}"] = True
        return result
    if copy_at_end or (spacing is None) == (extent is None):
        raise ValueError("Expected exactly one row distance.")
    if extent is None:
        return {count_key: count, spacing_key: spacing}
    return {
        count_key: count,
        f"distance{axis}": "count_extent",
        f"extent{axis}": extent,
    }
