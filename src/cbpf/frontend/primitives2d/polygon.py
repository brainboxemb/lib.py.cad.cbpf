"""Point-based closed contour authoring."""

from collections.abc import Sequence

from cbpf.frontend.construction.path import PathBuilder
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.primitives2d.path import Path2D
from cbpf.frontend.shapes.shape2d import Shape2D


class Polygon2D(Path2D):
    """Create a closed contour from ordered local XY vertices."""

    def __init__(
        self,
        points: Sequence[
            tuple[Scalar, Scalar]
            | tuple[Scalar, Scalar, Scalar]
            | tuple[str, tuple[Scalar, Scalar] | tuple[Scalar, Scalar, Scalar]]
        ],
    ) -> None:
        """Create a closed polygon.

        Args:
            points: Named or unnamed vertices; names also label outgoing edges.
        """
        Shape2D.__init__(self, PathBuilder._polygon(points))
