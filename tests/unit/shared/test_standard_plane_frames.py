"""Shared standard coordinate frames and their inverse mapping."""

import pytest

from forge.shared.geometry import Plane
from forge.shared.geometry.frame import cross
from forge.shared.geometry.plane import standard_frame


@pytest.mark.parametrize(
    ("plane", "u", "v", "normal"),
    [
        (Plane.XY, (1, 0, 0), (0, 1, 0), (0, 0, 1)),
        (Plane.XZ, (1, 0, 0), (0, 0, 1), (0, -1, 0)),
        (Plane.YZ, (0, 1, 0), (0, 0, 1), (1, 0, 0)),
    ],
)
def test_standard_plane_basis(plane, u, v, normal):
    """Resolve the right-handed basis of a standard plane.

    Given: A standard XY, XZ or YZ plane and independent basis vectors.
    When: Resolve its frame and transform a local vector there and back.
    Then: The frame matches the basis, normal and original local vector.
    """
    frame = standard_frame(plane)
    assert (frame.x, frame.y, frame.z) == (u, v, normal)
    assert cross(frame.x, frame.y) == normal
    assert frame.local(frame.vector((3, 5, 7))) == (3, 5, 7)
