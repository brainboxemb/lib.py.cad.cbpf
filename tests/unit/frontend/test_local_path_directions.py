"""Frontend path directions follow the sketch-local coordinate system."""

from forge import Close, Down, Left, Path2D, Right, Start, Up


def test_direction_helpers_remain_local():
    """Keep directional path helpers in local coordinates.

    Given: A closed orthogonal path authored with direction helpers.
    When: Convert the public path to its neutral IR.
    Then: Vertices equal the independently specified local coordinate sequence.
    """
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
