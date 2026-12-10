"""Signed principal axis shorthand at public authoring boundaries."""

import pytest

from cbpf import (
    Axis,
    AxisLine,
    Box,
    Circle2D,
    Cone,
    CounterboreHole,
    CountersinkHole,
    Cylinder,
    Edges,
    ForgeError,
    Hole,
    Sketch,
    ThreadedHole,
    Vector,
)


@pytest.mark.parametrize(
    ("axis", "token", "positive", "negative"),
    [
        (Axis.X, "X", (1, 0, 0), (-1, 0, 0)),
        (Axis.Y, "Y", (0, 1, 0), (0, -1, 0)),
        (Axis.Z, "Z", (0, 0, 1), (0, 0, -1)),
    ],
)
def test_signed_axis_values(axis, token, positive, negative):
    """Given: A principal Axis with independently expected directions.
    When: Negate it and inspect the original value.
    Then: Return the negative unit Vector and retain the positive enum contract.
    """
    assert tuple(Axis) == (Axis.X, Axis.Y, Axis.Z)
    assert Axis(token) is axis
    assert axis.value == token
    assert axis.unit_vector() == positive
    assert -axis == Vector(*negative)


@pytest.mark.parametrize(
    ("axis", "expected"),
    [(Axis.X, (-1, 0, 0)), (Axis.Y, (0, -1, 0)), (Axis.Z, (0, 0, -1))],
)
@pytest.mark.verifies("VER-DRILL-SIGNED-AXIS", id="TEST-DRILL-SIGNED-AXIS")
def test_signed_hole_direction(axis, expected):
    """Given: Each negative principal direction and all four Hole types.
    When: Create and place holes using the shorthand and explicit Vector.
    Then: Both declarations agree and retain the expected XYZ direction.
    """
    for constructor, options in (
        (Hole, {"d": 5}),
        (
            CounterboreHole,
            {"d": 5, "counterbore_d": 8, "counterbore_depth": 2},
        ),
        (CountersinkHole, {"d": 5, "countersink_d": 8}),
        (ThreadedHole, {"thread": "M6"}),
    ):
        shorthand = constructor(**options, direction=-axis)
        explicit = constructor(**options, direction=Vector(*expected))
        assert shorthand == explicit
        assert shorthand.at(0, 0, 0).direction == expected


@pytest.mark.parametrize(
    ("axis", "expected"),
    [(Axis.X, (-1, 0, 0)), (Axis.Y, (0, -1, 0)), (Axis.Z, (0, 0, -1))],
)
def test_signed_primitive_and_pattern_directions(axis, expected):
    """Given: A negative principal direction and an equivalent Vector.
    When: Author oriented primitives, an axis line and body patterns.
    Then: Their existing neutral intent is identical.
    """
    vector = Vector(*expected)
    assert AxisLine(-axis) == AxisLine(vector)
    assert Edges.parallel(-axis) == Edges.parallel(vector)
    assert Edges.parallel(-axis).direction == expected
    for constructor in (Cylinder, Cone):
        assert (
            constructor(d=10, h=20, axis=-axis).to_ir()
            == constructor(d=10, h=20, axis=vector).to_ir()
        )
    body = Box(10, 6, 4)
    assert (
        body.linear_pattern(count=3, spacing=20, direction=-axis).to_ir()
        == body.linear_pattern(count=3, spacing=20, direction=vector).to_ir()
    )
    assert (
        body.circular_pattern(count=3, angle=90, axis=-axis).to_ir()
        == body.circular_pattern(count=3, angle=90, axis=vector).to_ir()
    )


@pytest.mark.parametrize(
    ("axis", "expected"), [(Axis.X, (-1, 0, 0)), (Axis.Y, (0, -1, 0))]
)
def test_signed_sketch_pattern_direction(axis, expected):
    """Given: Two equivalent negative directions in the sketch plane.
    When: Author identical linear sketch patterns.
    Then: Their neutral pattern dictionaries agree.
    """
    patterns = []
    for direction in (-axis, Vector(*expected)):
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, count=3, spacing=20, direction=direction)
        patterns.append(sketch.to_ir().patterns[0].to_dict())
    assert patterns[0] == patterns[1]


def test_signed_axis_retains_operation_limits():
    """Given: A negative Z Vector and operations requiring other directions.
    When: Use it in a planar pattern or principal-axis rotation.
    Then: The existing direction restrictions still reject it.
    """
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, count=3, spacing=20, direction=-Axis.Z)
    with pytest.raises(ForgeError) as caught:
        Box(10, 6, 4).rotate(axis=-Axis.Z, angle=90)
    assert caught.value.code == "INVALID_ROTATION"
