"""Independent shared homogeneous rotation matrix contracts."""

from cbpf.shared.geometry.rotation import about_point


def test_matrix_fixes_moved_pivot():
    """Given: A 90-degree Z rotation about (100, 0, 0).
    When: Construct the homogeneous rotation matrix.
    Then: The rotation and translation entries fix the moved pivot exactly.
    """
    assert about_point((0, 0, 90), (100, 0, 0)) == (
        (0, -1, 0, 100),
        (1, 0, 0, -100),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    )


def test_ordered_xyz_matrix():
    """Given: A rotation of (90, 0, 90) degrees about the origin.
    When: Construct the ordered XYZ homogeneous matrix.
    Then: Its entries match the independent expected axis mapping.
    """
    assert about_point((90, 0, 90), (0, 0, 0)) == (
        (0, 0, 1, 0),
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 0, 1),
    )
