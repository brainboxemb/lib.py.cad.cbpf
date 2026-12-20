"""Native regular polygon translation."""

import math

from cbpf.backend.solidcraft.commands.sketch import SketchRegularPolygonCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.primitive import EntityTranslator
from cbpf.ir.parameter import parameter_references
from cbpf.ir.scalar import BinaryIR, LiteralIR, ScalarIR, scale_scalar
from cbpf.ir.sketch import RegularPolygon2DIR


class RegularPolygonTranslator(EntityTranslator[RegularPolygon2DIR]):
    """Use one native associative apothem convention for both input sizes."""

    geometry_type = RegularPolygon2DIR

    def translate(self, entity: RegularPolygon2DIR) -> SketchRegularPolygonCommand:
        """Convert opposing corner diameter without freezing size parameters."""
        x, y = entity.position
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
        center_driven = any(
            isinstance(value, ScalarIR) and parameter_references(value)
            for value in (x, y)
        )
        size_driven = isinstance(flats, ScalarIR) and bool(parameter_references(flats))
        return SketchRegularPolygonCommand(
            (native_scalar(x), native_scalar(y)),
            native_scalar(flats),
            entity.sides,
            center_driven=center_driven,
            fixed_radius=(
                native_scalar(scale_scalar(flats, 0.5))
                if center_driven and not size_driven
                else None
            ),
        )
