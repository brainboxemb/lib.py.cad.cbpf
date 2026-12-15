"""Translate typed sketch copy operations without predicting native IDs."""

from cbpf.backend.solidcraft.commands.sketch_pattern import SketchPatternCommand
from cbpf.backend.solidcraft.pattern_alignment import native_alignment
from cbpf.backend.solidcraft.sketch_grid import GridBinding
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.pattern_distance import distance_parameters
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    RectangularPatternIR,
    SketchOperationIR,
)


def translate_pattern(pattern: SketchOperationIR) -> SketchPatternCommand:
    """Lower counts, distances and angles in their typed native units."""
    if isinstance(pattern, RectangularPatternIR):
        params = distance_parameters(
            pattern.count,
            pattern.spacing,
            pattern.extent,
            pattern.spacing_list,
            pattern.copy_at_end,
            count_key="count",
            spacing_key="spacing",
        )
        count = params.get("count")
        if pattern.auto_suppress and isinstance(count, str):
            # Keep zero legal without masking negative or fractional counts.
            params["count"] = f"if({count}, {count}, 1)"
        params.update(
            {
                "count2": native_scalar(pattern.count2, ""),
                "dir": list(pattern.direction),
                "alignment": native_alignment(pattern.alignment),
                "alignment2": native_alignment(pattern.alignment2),
                "reversed": pattern.reversed,
                "reversed2": pattern.reversed2,
            }
        )
        if pattern.direction2 is not None:
            params["dir2"] = list(pattern.direction2)
        if pattern.spacing2 is not None:
            params["spacing2"] = native_scalar(pattern.spacing2)
        stations, pitch = pattern.initial_row
        shape = pattern.initial_shape
        grid = GridBinding(
            shape,
            pattern.direction,
            pattern.direction2,
            (
                pitch,
                (pitch or 0)
                if pattern.spacing2 is None
                else scalar_value(pattern.spacing2),
            ),
            pattern.suppress,
            offsets=tuple(sorted(stations)) if pitch is None else None,
        )
        return SketchPatternCommand(
            "sketch.pattern.rectangular",
            pattern.source,
            params,
            shape[0] * shape[1] - 1,
            grid=grid,
        )
    if isinstance(pattern, CircularPatternIR):
        return SketchPatternCommand(
            "sketch.pattern.circular",
            pattern.source,
            {
                "count": native_scalar(pattern.count, ""),
                "center": list(pattern.center),
                "angle": native_scalar(pattern.angle, "deg"),
                "alignment": native_alignment(pattern.alignment),
                "reversed": pattern.reversed,
            },
            int(scalar_value(pattern.count)) - 1,
        )
    return SketchPatternCommand(
        "sketch.mirror", pattern.source, {"line": pattern.axis.lower()}, 1
    )
