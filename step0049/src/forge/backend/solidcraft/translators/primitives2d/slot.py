"""Translate straight slot intent to native dimensioned geometry."""

import math

from forge.backend.solidcraft.commands.sketch import SketchStraightSlotCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.scalar import (
    FunctionIR,
    ScalarIR,
    add_scalar,
    scalar_value,
    scale_scalar,
)
from forge.ir.sketch import StraightSlot2DIR
from forge.shared.diagnostics import ForgeError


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
