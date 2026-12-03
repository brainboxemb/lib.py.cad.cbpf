"""Public two-section native loft authoring."""

from forge.frontend.authoring import register, require_owned
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.sketch import Sketch
from forge.ir.loft import LoftIR
from forge.ir.shape import ShapeIR
from forge.shared.diagnostics import ForgeError


def Loft(sections: list[Sketch], *, name: str | None = None) -> Shape:
    """Connect two completed closed profiles with one native solid loft.

    Args:
        sections: Two standalone sketches on distinct parallel principal planes.
        name: Optional name of a standalone new body.

    Returns:
        One Shape with ordered section dependencies, usable in a join or cut.
    """
    if (
        not isinstance(sections, list)
        or len(sections) != 2
        or not all(isinstance(s, Sketch) for s in sections)
    ):
        raise ForgeError(
            "INVALID_LOFT",
            "Expected two completed Sketch objects.",
            "model_definition",
        )
    first, second = sections
    require_owned(first, second)
    result = Shape(ShapeIR(LoftIR((first.to_ir(), second.to_ir())), name=name))
    register(result, first, second)
    return result
