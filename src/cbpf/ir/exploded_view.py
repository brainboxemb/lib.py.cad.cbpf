"""Document-level exploded presentation intent, without native identities."""

import math
from dataclasses import dataclass

from cbpf.ir.component import ComponentIR, OccurrenceIR, OwnerObject, definition_of
from cbpf.shared.diagnostics import ForgeError

OccurrenceTarget = ComponentIR | OccurrenceIR


def invalid_exploded(message: str) -> ForgeError:
    """Report invalid authored presentation."""
    return ForgeError("INVALID_EXPLODED_VIEW", message, "model_definition")


def occurrence_paths(
    objects: tuple[OwnerObject, ...],
) -> tuple[tuple[tuple[int, ...], tuple[OccurrenceTarget, ...]], ...]:
    """Enumerate physical occurrence paths, including shared nested children."""
    paths: list[tuple[tuple[int, ...], tuple[OccurrenceTarget, ...]]] = []

    def walk(
        items: tuple[OwnerObject, ...],
        indices: tuple[int, ...],
        parents: tuple[OccurrenceTarget, ...],
    ) -> None:
        for index, obj in enumerate(items):
            if isinstance(obj, (ComponentIR, OccurrenceIR)):
                path = (*parents, obj)
                address = (*indices, index)
                paths.append((address, path))
                walk(definition_of(obj).objects, address, path)

    walk(objects, (), ())
    return tuple(paths)


@dataclass(frozen=True)
class ExplodedMoveIR:
    """One finite world-space displacement of an authored occurrence."""

    target: OccurrenceTarget
    translate: tuple[float, float, float]

    def __post_init__(self) -> None:
        """Reject symbolic, degenerate or out-of-range displacements."""
        if not isinstance(self.target, (ComponentIR, OccurrenceIR)):
            raise invalid_exploded("Select an exact component occurrence.")
        if (
            not isinstance(self.translate, tuple)
            or len(self.translate) != 3
            or any(
                type(value) not in (int, float) or not math.isfinite(value)
                for value in self.translate
            )
            or not 0 < math.hypot(*self.translate) < 1e7
        ):
            raise invalid_exploded("Use a nonzero finite XYZ displacement in mm.")


@dataclass(frozen=True)
class ExplodedViewIR:
    """Named automatic or explicitly displaced presentation."""

    name: str
    scale: float | None = None
    moves: tuple[ExplodedMoveIR, ...] | None = None

    def __post_init__(self) -> None:
        """Keep automatic and explicit native modes mutually exclusive."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise invalid_exploded("Use a nonempty exploded view name.")
        if self.scale is not None and (
            type(self.scale) not in (int, float)
            or not math.isfinite(self.scale)
            or not 0 < self.scale <= 100
        ):
            raise invalid_exploded(
                "Automatic scale must be greater than 0 and at most 100."
            )
        if self.moves is not None:
            if (
                self.scale is not None
                or not isinstance(self.moves, tuple)
                or not 0 < len(self.moves) <= 10000
                or not all(isinstance(move, ExplodedMoveIR) for move in self.moves)
            ):
                raise invalid_exploded("Use automatic scale or a nonempty move list.")
            if len({id(move.target) for move in self.moves}) != len(self.moves):
                raise invalid_exploded("Each occurrence may be displaced only once.")

    def to_dict(self, objects: tuple[OwnerObject, ...]) -> dict[str, object]:
        """Serialize local occurrence paths rather than generated native IDs."""
        result: dict[str, object] = {"name": self.name}
        if self.scale is not None:
            result["scale"] = self.scale
        if self.moves is not None:
            paths = occurrence_paths(objects)
            result["moves"] = [
                {
                    "path": list(next(i for i, p in paths if p[-1] is move.target)),
                    "translate": list(move.translate),
                }
                for move in self.moves
            ]
        return result


def validate_exploded_views(
    objects: tuple[OwnerObject, ...],
    views: tuple[ExplodedViewIR, ...],
    active: str | None,
) -> None:
    """Validate document scope, names and unambiguous physical identities."""
    if not views and active is None:
        return
    paths = occurrence_paths(objects)
    if len(paths) < 2:
        raise invalid_exploded("Select an assembly with multiple occurrences.")
    names: set[str] = set()
    for view in views:
        if not isinstance(view, ExplodedViewIR) or view.name in names:
            raise invalid_exploded("Exploded view names must be unique.")
        names.add(view.name)
        for move in view.moves or ():
            if sum(p[-1] is move.target for _, p in paths) != 1:
                raise invalid_exploded(
                    "Select a unique physical occurrence in the final assembly."
                )
    if active is not None and active not in names:
        raise invalid_exploded("Select a declared exploded view.")
