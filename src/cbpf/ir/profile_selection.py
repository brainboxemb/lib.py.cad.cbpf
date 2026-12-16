"""Native-independent exact region and initial grid selection intent."""

import math
from dataclasses import dataclass

from cbpf.ir.pattern_quantities import validate_grid_indices
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.ir.sketch_pattern import RectangularPatternIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class PointProfileSelectionIR:
    """Fixed local XY points selecting native closed material regions."""

    points: tuple[tuple[float, float], ...]

    def __post_init__(self) -> None:
        """Reject empty, duplicate or invalid local points."""
        if not self.points or any(
            not isinstance(point, tuple)
            or len(point) != 2
            or any(
                type(value) not in (int, float) or not math.isfinite(value)
                for value in point
            )
            for point in self.points
        ):
            raise _invalid("Expected nonempty finite local XY points.")
        if len(set(self.points)) != len(self.points):
            raise _invalid("Repeated profile point.")

    def to_dict(self) -> dict[str, object]:
        """Retain semantic points rather than native region IDs."""
        return {"type": "points", "points": [list(point) for point in self.points]}


@dataclass(frozen=True)
class PatternProfileSelectionIR:
    """Fixed subset or complement of initially authored circle grid positions."""

    pattern: int
    indices: tuple[tuple[int, int], ...]
    exclude: bool = False

    def selected_indices(self, sketch: SketchIR) -> tuple[tuple[int, int], ...]:
        """Validate ownership and resolve the initial normal grid positions."""
        if type(self.pattern) is not int or not 0 <= self.pattern < len(
            sketch.patterns
        ):
            raise _invalid("Expected a pattern in the extrusion sketch.")
        operation = sketch.patterns[self.pattern]
        if (
            not isinstance(operation, RectangularPatternIR)
            or operation.source.pattern
            or not isinstance(sketch.entities[operation.source.index], Circle2DIR)
        ):
            raise _invalid("Selection requires a rectangular single-circle grid.")
        shape = (
            int(scalar_value(operation.count)),
            int(scalar_value(operation.count2)),
        )
        validate_grid_indices(self.indices, shape, code="INVALID_SKETCH_PATTERN")
        if not self.indices:
            raise _invalid("Expected nonempty grid selection.")
        active = {(i, j) for i in range(shape[0]) for j in range(shape[1])} - set(
            operation.suppress
        )
        requested = set(self.indices)
        if not requested <= active:
            raise _invalid("Selection references a suppressed grid position.")
        selected = active - requested if self.exclude else requested
        if not selected:
            raise _invalid("Profile selection is empty.")
        return tuple(sorted(selected))

    def to_dict(self) -> dict[str, object]:
        """Serialize the initial semantic positions."""
        return {
            "type": "pattern",
            "pattern": self.pattern,
            "indices": [list(index) for index in self.indices],
            "exclude": self.exclude,
        }


ProfileSelectionIR = PointProfileSelectionIR | PatternProfileSelectionIR


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_PROFILE_SELECTION", message, "model_definition")
