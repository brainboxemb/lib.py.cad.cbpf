"""Native regular polygon translation."""

import math

from forge.backend.solidcraft.commands.sketch import SketchRegularPolygonCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from forge.ir.scalar import BinaryIR, LiteralIR, ScalarIR
from forge.ir.sketch import RegularPolygon2DIR
from forge.shared.diagnostics import ForgeError


class RegularPolygonTranslator(EntityTranslator[RegularPolygon2DIR]):
    """Use one native associative apothem convention for both input sizes."""

    geometry_type = RegularPolygon2DIR

    def translate(self, entity: RegularPolygon2DIR) -> SketchRegularPolygonCommand:
        """Convert opposing corner diameter without freezing size parameters."""
        x, y = entity.position
        if isinstance(x, ScalarIR) or isinstance(y, ScalarIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Native polygon center requires literal coordinates.",
                "backend_translation",
            )
        flats = entity.across_flats
        if flats is None:
            corners = entity.across_corners
            assert corners is not None
            factor = math.cos(math.pi / entity.sides)
            flats = (
                BinaryIR("*", LiteralIR(factor), corners)
                if isinstance(corners, ScalarIR)
                else factor * corners
            )
        return SketchRegularPolygonCommand((x, y), native_scalar(flats), entity.sides)
