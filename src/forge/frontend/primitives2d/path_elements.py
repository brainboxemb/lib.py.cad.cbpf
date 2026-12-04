"""Typed declarative path authoring elements."""

from forge.frontend.parameters import Scalar, dimension_value
from forge.ir.dimensions import positive_scalar_dimension


class Start:
    """Set the initial sketch-local point."""

    def __init__(
        self,
        x: Scalar,
        y: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Set the initial sketch-local point.

        Args:
            x: Absolute X coordinate in mm.
            y: Absolute Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic vertex name.
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.name = name


class LineTo:
    """Draw a line to an absolute sketch-local point."""

    def __init__(
        self,
        x: Scalar,
        y: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Draw a line to an absolute sketch-local point.

        Args:
            x: Absolute X coordinate in mm.
            y: Absolute Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic segment name.
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.name = name


class LineBy:
    """Draw a line by a relative XY displacement."""

    def __init__(
        self,
        dx: Scalar,
        dy: Scalar,
        *,
        radius: Scalar | None = None,
        name: str | None = None,
    ) -> None:
        """Draw a line by a relative XY displacement.

        Args:
            dx: Relative X coordinate in mm.
            dy: Relative Y coordinate in mm.
            radius: Optional transition radius at the theoretical start.
            name: Optional semantic segment name.
        """
        self.dx = dx
        self.dy = dy
        self.radius = radius
        self.name = name


class Right(LineBy):
    """Draw a relative line right along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(distance, 0, radius=radius, name=name)


class Left(LineBy):
    """Draw a relative line left along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(-distance, 0, radius=radius, name=name)


class Up(LineBy):
    """Draw a relative line up along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(0, distance, radius=radius, name=name)


class Down(LineBy):
    """Draw a relative line down along a sketch axis."""

    def __init__(
        self, distance: Scalar, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Draw a line of positive length.

        Args:
            distance: Positive length in mm.
            radius: Optional rounding of the transition into this line.
            name: Optional semantic segment name.
        """
        positive_scalar_dimension(dimension_value(distance), "distance")
        super().__init__(0, -distance, radius=radius, name=name)


class ArcTo:
    """Draw an exact circular arc through absolute coordinates."""

    def __init__(
        self,
        *,
        through: tuple[Scalar, Scalar],
        end: tuple[Scalar, Scalar],
        name: str | None = None,
    ) -> None:
        """Define an arc through a point and ending at a point.

        Args:
            through: Absolute XY point on the arc.
            end: Absolute XY endpoint.
            name: Optional semantic arc name.
        """
        self.through = through
        self.end = end
        self.name = name


class ArcBy:
    """Draw an exact circular arc through relative coordinates."""

    def __init__(
        self,
        *,
        through: tuple[Scalar, Scalar],
        end: tuple[Scalar, Scalar],
        name: str | None = None,
    ) -> None:
        """Define an arc through a point and ending at a point.

        Args:
            through: Relative XY point on the arc.
            end: Relative XY endpoint.
            name: Optional semantic arc name.
        """
        self.through = through
        self.end = end
        self.name = name


class Close:
    """Close the path with a straight segment if necessary."""

    def __init__(
        self, *, radius: Scalar | None = None, name: str | None = None
    ) -> None:
        """Close the path.

        Args:
            radius: Optional rounding into the closing line.
            name: Optional closing line name.
        """
        self.radius = radius
        self.name = name
