"""Public ring torus primitive."""

from cbpf.frontend.construction.primitives3d import torus
from cbpf.frontend.parameters import Scalar
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.shared.geometry import Anchor


class Torus(Shape3D):
    """A native ring torus around Z with an oriented bounds anchor."""

    def __init__(
        self,
        *,
        major: Scalar,
        minor: Scalar,
        anchor: Anchor | str = Anchor.CENTER,
        name: str | None = None,
    ) -> None:
        """Create a torus intent.

        Args:
            major: Radius from the axis to the tube center.
            minor: Positive tube radius smaller than major.
            anchor: Bounds datum at the local origin.
            name: Optional authored body name.
        """
        super().__init__(torus(major=major, minor=minor, anchor=anchor, name=name))
