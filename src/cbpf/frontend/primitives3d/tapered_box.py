"""A straight rectangular base with an inward drafted upper section."""

from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.dimensions import positive_scalar_dimension
from cbpf.ir.scalar import scalar_value
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor


def TaperedBox(
    length: Scalar,
    width: Scalar,
    height: Scalar,
    *,
    from_z: Scalar,
    inset: Scalar,
    anchor: Anchor | str = Anchor.CENTER,
    name: str | None = None,
) -> Shape3D:
    """Create a rectangular solid with a straight base and inward drafted top.

    Args:
        length: Outer X dimension in mm.
        width: Outer Y dimension in mm.
        height: Total Z dimension in mm.
        from_z: Transition height measured from the bottom in mm.
        inset: Inward offset of each side at the top in mm.
        anchor: Outer bounds datum at the authored origin.
        name: Optional body name.

    Returns:
        One solid composed of two native extrusions.
    """
    from cbpf.frontend.parameters.cadmath import atan
    from cbpf.frontend.primitives2d.rectangle import Rectangle2D
    from cbpf.frontend.sketches.sketch import Sketch

    x_size = _positive(length, "length")
    w = _positive(width, "width")
    h = _positive(height, "height")
    transition = _positive(from_z, "from_z")
    offset = _positive(inset, "inset")
    if transition >= h or 2 * offset >= min(x_size, w):
        raise ForgeError(
            "INVALID_TAPERED_BOX",
            "Transition must be inside the height and inset below half either side.",
            "model_definition",
        )
    try:
        ax, ay, az = Anchor(anchor).vector
    except (TypeError, ValueError) as error:
        raise ForgeError(
            "INVALID_TAPERED_BOX",
            "Expected an outer bounds Anchor.",
            "model_definition",
        ) from error
    origin = (
        -ax * length / 2 if ax else 0,
        -ay * width / 2 if ay else 0,
        -(az + 1) * height / 2 if az != -1 else 0,
    )
    label = name or "TaperedBox"
    with Sketch(f"{label} base", origin=origin) as lower:
        Rectangle2D(length, width)
    base = lower.extrude(from_z, name=name)
    with Sketch(f"{label} upper", plane=base.top) as upper:
        Rectangle2D(length, width)
    return base + upper.extrude(
        height - from_z, taper_deg=-atan(inset / (height - from_z))
    )


def _positive(value: Scalar, name: str) -> float:
    return scalar_value(positive_scalar_dimension(dimension_value(value), name))
