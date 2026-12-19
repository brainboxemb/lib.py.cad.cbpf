"""Author a solid loft from two completed sketch sections."""

from cbpf.frontend.authoring import require_owned
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.frontend.operations.creation import create_solid
from cbpf.frontend.sketch import Sketch
from cbpf.ir.loft import LoftIR
from cbpf.shared.diagnostics import ForgeError


def Loft(sections: list[Sketch], *, name: str | None = None) -> Shape3D:
    """Connect two completed closed profiles with one solid loft.

    Args:
        sections: Two standalone sketches on distinct parallel principal planes.
        name: Optional name of a standalone new body.

    Returns:
        One Shape3D with ordered section dependencies, usable in a join or cut.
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
    return create_solid(
        LoftIR((first.to_ir(), second.to_ir())), first, second, name=name
    )
