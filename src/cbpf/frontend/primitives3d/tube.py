"""Production-compatible hollow sections composed from existing solid features."""

from cbpf.frontend.parameters import Scalar, dimension_value, half
from cbpf.frontend.primitives3d.box import Box
from cbpf.frontend.primitives3d.cylinder import Cylinder
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.dimensions import positive_scalar_dimension
from cbpf.ir.scalar import scalar_value
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Direction, Faces


def Tube(
    *,
    d: Scalar,
    wall: Scalar,
    h: Scalar,
    axis: Axis = Axis.Z,
    anchor: Anchor | str = Anchor.CENTER,
) -> Shape3D:
    """Create a round tube using an inward shell with both axial ends open.

    Args:
        d: Positive outer diameter in mm.
        wall: Positive radial wall thickness below half the diameter.
        h: Positive axial length in mm.
        axis: Principal cylinder axis.
        anchor: Outer bounds datum at the authored origin.

    Returns:
        One native cylinder followed by an inward shell.
    """
    diameter, thickness = _positive(d, "d"), _positive(wall, "wall")
    _positive(h, "h")
    if 2 * thickness >= diameter:
        raise _invalid("Tube wall must be below half the outer diameter.")
    try:
        openings = {
            Axis.X: (Faces.LEFT, Faces.RIGHT),
            Axis.Y: (Faces.FRONT, Faces.BACK),
            Axis.Z: (Faces.BOTTOM, Faces.TOP),
        }[Axis(axis)]
    except (TypeError, ValueError) as error:
        raise _invalid("Tube requires Axis.X/Y/Z.") from error
    return Cylinder(d=d, h=h, axis=axis, anchor=anchor).shell(wall, open=openings)


def RectTube(
    width: Scalar,
    depth: Scalar,
    wall: Scalar,
    h: Scalar,
    *,
    anchor: Anchor | str = Anchor.CENTER,
) -> Shape3D:
    """Create a sharp-corner rectangular tube with native inward wall thickness.

    Args:
        width: Outer X dimension in mm.
        depth: Outer Y dimension in mm.
        wall: Positive wall thickness below half either outer dimension.
        h: Positive Z length in mm.
        anchor: Outer bounds datum at the authored origin.

    Returns:
        One native box followed by an inward shell.
    """
    w = _positive(width, "width")
    d = _positive(depth, "depth")
    t = _positive(wall, "wall")
    _positive(h, "h")
    if 2 * t >= min(w, d):
        raise _invalid("RectTube wall must be below half either outer dimension.")
    return Box(width, depth, h, anchor=anchor).shell(
        wall, open=(Faces.BOTTOM, Faces.TOP)
    )


def OvalTube(
    width: Scalar,
    depth: Scalar,
    wall: Scalar,
    h: Scalar,
    *,
    anchor: Anchor | str = Anchor.CENTER,
) -> Shape3D:
    """Create a true elliptical tube with constant inward wall thickness.

    Args:
        width: Full major X diameter, greater than depth.
        depth: Full minor Y diameter.
        wall: Positive wall below the minimum radius of curvature.
        h: Positive Z length in mm.
        anchor: Outer bounds datum at the authored origin.

    Returns:
        Exact ellipse, signed or symmetric extrusion and native shell.
    """
    from cbpf.frontend.primitives2d.ellipse import Ellipse2D
    from cbpf.frontend.sketches.sketch import Sketch

    w = _positive(width, "width")
    d = _positive(depth, "depth")
    t = _positive(wall, "wall")
    _positive(h, "h")
    if w <= d:
        raise _invalid("OvalTube width must exceed depth; use Tube for a circle.")
    if t >= d * d / (2 * w):
        raise _invalid("OvalTube wall must be below the minimum radius of curvature.")
    try:
        ax, ay, az = Anchor(anchor).vector
    except (TypeError, ValueError) as error:
        raise _invalid("Expected an outer bounds Anchor.") from error
    direction = {
        -1: Direction.POSITIVE,
        0: Direction.BOTH,
        1: Direction.NEGATIVE,
    }[az]
    with Sketch("Oval tube profile") as sketch:
        Ellipse2D(width, depth).move(
            x=half(width) * -ax if ax else 0,
            y=half(depth) * -ay if ay else 0,
        )
    return sketch.extrude(h, dir=direction).shell(wall, open=(Faces.BOTTOM, Faces.TOP))


def _positive(value: Scalar, name: str) -> float:
    return scalar_value(positive_scalar_dimension(dimension_value(value), name))


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_TUBE", message, "model_definition")
