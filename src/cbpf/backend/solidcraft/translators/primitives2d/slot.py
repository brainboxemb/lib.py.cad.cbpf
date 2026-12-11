"""Translate straight slot intent to native dimensioned geometry."""

import math

from cbpf.backend.solidcraft.commands.sketch import (
    SketchCurvedSlotCommand,
    SketchStraightSlotCommand,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.parameter_edits import parameter_references
from cbpf.ir.scalar import (
    FunctionIR,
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
        """Use native points as seeds and drive their intended dimensions."""
        x, y = entity.position
        a = (add_scalar(entity.p0[0], x), add_scalar(entity.p0[1], y))
        b = (add_scalar(entity.p1[0], x), add_scalar(entity.p1[1], y))
        p0 = (scalar_value(a[0]), scalar_value(a[1]))
        p1 = (scalar_value(b[0]), scalar_value(b[1]))
        multiplier = 2 if entity.construction == "center_point" else 1
        if not any(isinstance(v, ScalarIR) for v in (*a, *b)):
            return SketchStraightSlotCommand(
                entity.construction,
                p0,
                p1,
                native_scalar(entity.width),
                multiplier * math.dist(p0, p1),
            )
        if not any(isinstance(v, ScalarIR) for v in (*entity.p0, *entity.p1)):
            x0, y0 = (scalar_value(v) for v in entity.p0)
            x1, y1 = (scalar_value(v) for v in entity.p1)
            dx, dy = x1 - x0, y1 - y0
            if dx != 0 and dy != 0:
                middle = (
                    a
                    if entity.construction == "center_point"
                    else (
                        add_scalar((x0 + x1) / 2, x),
                        add_scalar((y0 + y1) / 2, y),
                    )
                )
                return SketchStraightSlotCommand(
                    entity.construction,
                    p0,
                    p1,
                    native_scalar(entity.width),
                    multiplier * math.hypot(dx, dy),
                    (native_scalar(middle[0]), native_scalar(middle[1])),
                    angle=math.degrees(math.atan2(dy, dx)) % 180,
                )
        if a[1] == b[1] and p0[0] != p1[0]:
            index, axis = 0, "horizontal"
        elif a[0] == b[0] and p0[1] != p1[1]:
            index, axis = 1, "vertical"
        else:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Symbolic straight slot endpoints require a shared horizontal "
                "or vertical coordinate expression.",
                "backend_translation",
            )
        delta = add_scalar(b[index], scale_scalar(a[index], -1))
        length = (
            FunctionIR("abs", (delta,)) if isinstance(delta, ScalarIR) else abs(delta)
        )
        middle = (
            a
            if entity.construction == "center_point"
            else (
                scale_scalar(add_scalar(a[0], b[0]), 0.5),
                scale_scalar(add_scalar(a[1], b[1]), 0.5),
            )
        )
        return SketchStraightSlotCommand(
            entity.construction,
            p0,
            p1,
            native_scalar(entity.width),
            native_scalar(scale_scalar(length, multiplier)),
            (native_scalar(middle[0]), native_scalar(middle[1])),
            axis,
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
        if not isinstance(entity.width, ScalarIR) or not parameter_references(
            entity.width
        ):
            dimensions["width"] = width
        return SketchCurvedSlotCommand(
            kind,
            points,
            width,
            dimensions,
            seed_sweep,
        )


def _unsupported_curved_slot() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Curved slot symbolic points require a fixed center and positive X radius "
        "with sweep; other point or placement expressions are not qualified.",
        "backend_translation",
    )
