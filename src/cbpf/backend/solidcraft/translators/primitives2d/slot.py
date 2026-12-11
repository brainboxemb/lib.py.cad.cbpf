"""Translate straight slot intent to native dimensioned geometry."""

import math

from cbpf.backend.solidcraft.commands.sketch import (
    SketchCurvedSlotCommand,
    SketchStraightSlotCommand,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.parameter import parameter_references
from cbpf.ir.scalar import (
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_scalar,
)
from cbpf.ir.sketch import CurvedSlot2DIR, StraightSlot2DIR
from cbpf.shared.diagnostics import ForgeError


class StraightSlotTranslator(EntityTranslator[StraightSlot2DIR]):
    """Preserve the authored length convention and symbolic slot placement."""

    geometry_type = StraightSlot2DIR

    def translate(self, entity: StraightSlot2DIR) -> SketchStraightSlotCommand:
        """Place each parameter-driven point and hold any fixed endpoint."""
        x, y = entity.position
        a = (add_scalar(entity.p0[0], x), add_scalar(entity.p0[1], y))
        b = (add_scalar(entity.p1[0], x), add_scalar(entity.p1[1], y))
        width = native_scalar(entity.width)
        dimensions: dict[str, float | str] = {}
        if not _has_parameters(entity.width):
            dimensions["width"] = width
        first_driven, second_driven = _has_parameters(*a), _has_parameters(*b)
        if not first_driven and not second_driven:
            p0 = (scalar_value(a[0]), scalar_value(a[1]))
            p1 = (scalar_value(b[0]), scalar_value(b[1]))
            multiplier = 2 if entity.construction == "center_point" else 1
            dimensions["length"] = multiplier * math.dist(p0, p1)
            return SketchStraightSlotCommand(
                entity.construction, p0, p1, width, dimensions
            )
        if entity.construction == "overall":
            start, end = _overall_centers(a, b, width)
            return SketchStraightSlotCommand(
                "center_to_center", start, end, width, dimensions
            )
        start_point = (
            (native_scalar(a[0]), native_scalar(a[1]))
            if first_driven
            else (scalar_value(a[0]), scalar_value(a[1]))
        )
        end_point = (
            (native_scalar(b[0]), native_scalar(b[1]))
            if second_driven
            else (scalar_value(b[0]), scalar_value(b[1]))
        )
        fixed_endpoint = (
            None if first_driven and second_driven else 1 if first_driven else 0
        )
        return SketchStraightSlotCommand(
            entity.construction,
            start_point,
            end_point,
            width,
            dimensions,
            fixed_endpoint=fixed_endpoint,
        )


class CurvedSlotTranslator(EntityTranslator[CurvedSlot2DIR]):
    """Lower fixed centreline points or an associative axial radius and sweep."""

    geometry_type = CurvedSlot2DIR

    def translate(self, entity: CurvedSlot2DIR) -> SketchCurvedSlotCommand:
        """Never silently freeze unsupported coordinate dependencies."""
        if any(isinstance(v, ScalarIR) for v in entity.position):
            raise _unsupported_curved_slot()
        radius, sweep = entity.arc_geometry()
        points: dict[str, list[float]] = {}
        for name, point in (
            ("start", entity.start),
            ("center", entity.center),
            ("through", entity.through),
            ("end", entity.end),
        ):
            if point is None:
                continue
            if any(isinstance(v, ScalarIR) for v in point) and name != "start":
                raise _unsupported_curved_slot()
            points[name] = [
                scalar_value(v) + scalar_value(offset)
                for v, offset in zip(point, entity.position, strict=True)
            ]
        radius_expr: float | ScalarIR = radius
        if any(isinstance(v, ScalarIR) for v in entity.start):
            center = entity.center
            if (
                entity.construction != "arc_center"
                or center is None
                or entity.end is not None
                or entity.start[1] != center[1]
                or scalar_value(entity.start[0]) <= scalar_value(center[0])
            ):
                raise _unsupported_curved_slot()
            radius_expr = add_scalar(entity.start[0], scale_scalar(center[0], -1))
        kind = entity.construction
        if kind == "arc_three_point":
            a, b, d = (points[key] for key in ("start", "through", "end"))
            bx, by = b[0] - a[0], b[1] - a[1]
            dx, dy = d[0] - a[0], d[1] - a[1]
            cross = bx * dy - by * dx
            u, v = bx * bx + by * by, dx * dx + dy * dy
            numeric_center = [
                a[0] + (dy * u - by * v) / (2 * cross),
                a[1] + (bx * v - dx * u) / (2 * cross),
            ]
            # Native center arcs run CCW; reverse clockwise authored endpoints.
            points = {"center": numeric_center, "start": a if cross > 0 else d}
            kind = "arc_center"
        dimensions: dict[str, float | str] = {}
        seed_sweep = None
        if kind == "arc_center":
            dimensions["radius"] = native_scalar(radius_expr)
            dimensions["sweep"] = native_scalar(
                entity.sweep if entity.sweep is not None else sweep, "deg"
            )
            if entity.sweep is not None or entity.construction == "arc_three_point":
                seed_sweep = sweep
        width = native_scalar(entity.width)
        # SolidCraft only drives creator widths that reference parameters.
        # Dimension a fixed width before locating the remaining sketch points.
        if not _has_parameters(entity.width):
            dimensions["width"] = width
        return SketchCurvedSlotCommand(
            kind,
            points,
            width,
            dimensions,
            seed_sweep,
        )


def _overall_centers(
    a: tuple[float | ScalarIR, float | ScalarIR],
    b: tuple[float | ScalarIR, float | ScalarIR],
    width: float | str,
) -> tuple[tuple[str, str], tuple[str, str]]:
    """Drive cap centers inward from the two authored overall endpoints."""
    ax, ay = (_length_expression(native_scalar(v)) for v in a)
    bx, by = (_length_expression(native_scalar(v)) for v in b)
    dx, dy = f"(({bx} - {ax}) / 1 mm)", f"(({by} - {ay}) / 1 mm)"
    length = f"sqrt({dx} * {dx} + {dy} * {dy})"
    half = f"({_length_expression(width)} / 2)"
    x, y = f"({half} * {dx} / {length})", f"({half} * {dy} / {length})"
    return (f"({ax} + {x})", f"({ay} + {y})"), (f"({bx} - {x})", f"({by} - {y})")


def _length_expression(value: float | str) -> str:
    return value if isinstance(value, str) else f"{value} mm"


def _has_parameters(*values: float | ScalarIR) -> bool:
    return any(
        isinstance(value, ScalarIR) and parameter_references(value) for value in values
    )


def _unsupported_curved_slot() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Curved slot symbolic points require a fixed center and positive X radius "
        "with sweep; other point or placement expressions are not qualified.",
        "backend_translation",
    )
