"""Neutral standard frames and local path direction intent."""

import pytest

from forge import Close, Down, Left, Path2D, Plane, Right, Start, Up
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
    frame = standard_frame(plane)
    assert (frame.x, frame.y, frame.z) == (u, v, normal)
    assert cross(frame.x, frame.y) == normal
    assert frame.local(frame.vector((3, 5, 7))) == (3, 5, 7)


def test_direction_helpers_remain_local():
    path = Path2D(
        [Start(0, 0), Right(20), Up(5), Left(12), Up(9), Left(8), Down(14), Close()]
    )
    assert tuple(v.point for v in path.to_ir().vertices) == (
        (0, 0),
        (20, 0),
        (20, 5),
        (8, 5),
        (8, 14),
        (0, 14),
    )
