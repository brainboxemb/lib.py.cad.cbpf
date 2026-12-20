"""Neutral standard-plane cap datums retain signed scalar extent and owner."""

import pytest

from cbpf.ir import BooleanIR, Circle2DIR, ExtrudeIR, Rectangle2DIR, Shape3DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR, ScalarIR, scalar_value
from cbpf.ir.shape import Reference
from cbpf.ir.sketch import RoundedRectangle2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Plane


@pytest.mark.parametrize(
    ("plane", "positive", "negative", "axis", "sign"),
    [
        (Plane.XY, "top", "bottom", 2, 1),
        (Plane.XZ, "front", "back", 1, -1),
        (Plane.YZ, "right", "left", 0, 1),
    ],
)
@pytest.mark.parametrize(
    ("direction", "extents"),
    [
        (Direction.POSITIVE, (0, 12)),
        (Direction.NEGATIVE, (-12, 0)),
        (Direction.BOTH, (-6, 6)),
    ],
)
def test_standard_plane_caps(plane, positive, negative, axis, sign, direction, extents):
    """Derive both caps from authored symbolic extent, not observed topology.

    Given: A standard-plane rectangle, 12 mm named extent and 3 mm offset.
    When: Both cardinal cap references are resolved.
    Then: Signed support coordinates and opposing normals match the plane.
    """
    distance = ParameterIR("depth_mm", LiteralIR(12), "mm")
    sketch = SketchIR("Base", plane, (Rectangle2DIR(40, 30),), offset=3)
    owner = Shape3DIR(ExtrudeIR(sketch, distance, direction))

    for name, extent, outward in (
        (positive, extents[1], sign),
        (negative, extents[0], -sign),
    ):
        reference = Reference(owner, name)
        origin, frame = reference.extrusion_datum()
        assert tuple(scalar_value(v) for v in origin)[axis] == sign * (3 + extent)
        assert frame.z[axis] == outward
        if extent != 0:
            assert isinstance(origin[axis], ScalarIR)


def test_translated_cap_keeps_symbolic_offset():
    """Preserve both authored normal extent and relative motion.

    Given: A positive XZ extrusion with named depth and a named Y translation.
    When: Its front cap is resolved.
    Then: The Y coordinate is -7 mm and is still a scalar expression.
    """
    depth = ParameterIR("depth_mm", LiteralIR(12), "mm")
    shift = ParameterIR("shift_mm", LiteralIR(5), "mm")
    sketch = SketchIR("Base", Plane.XZ, (Rectangle2DIR(40, 30),))
    owner = Shape3DIR(ExtrudeIR(sketch, depth)).translated(0, shift, 0)

    origin, basis = Reference(owner, "front").extrusion_datum()

    assert isinstance(origin[1], ScalarIR)
    assert scalar_value(origin[1]) == -7
    assert basis.z == (0, -1, 0)


def test_side_datum_is_not_frozen_from_initial_profile():
    """Reject multiple-region side extrema without inventing a numeric support.

    Given: An extrusion of two authored closed regions.
    When: A profile-side datum is requested.
    Then: Unsupported material extrema are rejected without numeric fallback.
    """
    sketch = SketchIR("Base", Plane.XZ, (Rectangle2DIR(40, 30), Circle2DIR(10)))
    owner = Shape3DIR(ExtrudeIR(sketch, 12))

    with pytest.raises(ForgeError, match="Side datums"):
        Reference(owner, "top").extrusion_datum()


@pytest.mark.parametrize(
    ("plane", "name", "point", "normal"),
    [
        (Plane.XY, "right", (24, 0, 3), (1, 0, 0)),
        (Plane.XY, "left", (-16, 0, 3), (-1, 0, 0)),
        (Plane.XY, "front", (0, -17, 3), (0, -1, 0)),
        (Plane.XY, "back", (0, 13, 3), (0, 1, 0)),
        (Plane.XZ, "right", (24, -3, 0), (1, 0, 0)),
        (Plane.XZ, "left", (-16, -3, 0), (-1, 0, 0)),
        (Plane.XZ, "bottom", (0, -3, -17), (0, 0, -1)),
        (Plane.XZ, "top", (0, -3, 13), (0, 0, 1)),
        (Plane.YZ, "front", (3, -16, 0), (0, -1, 0)),
        (Plane.YZ, "back", (3, 24, 0), (0, 1, 0)),
        (Plane.YZ, "bottom", (3, 0, -17), (0, 0, -1)),
        (Plane.YZ, "top", (3, 0, 13), (0, 0, 1)),
    ],
)
def test_symbolic_rectangle_side_datums(plane, name, point, normal):
    """Retain the actual side extent of a displaced symbolic rectangle.

    Given: A rectangle with symbolic width, height and position on a standard plane.
    When: Each of its four in-plane cardinal supports is resolved.
    Then: The expected plane location, normal and scalar dependency are retained.
    """
    width = ParameterIR("width_mm", LiteralIR(40), "mm")
    height = ParameterIR("height_mm", LiteralIR(30), "mm")
    position = ParameterIR("position_mm", LiteralIR(4), "mm")
    sketch = SketchIR(
        "Base", plane, (Rectangle2DIR(width, height, (position, -2)),), offset=3
    )
    owner = Shape3DIR(ExtrudeIR(sketch, 12))

    origin, basis = Reference(owner, name).extrusion_datum()

    assert tuple(scalar_value(v) for v in origin) == point
    assert basis.z == normal
    assert any(isinstance(v, ScalarIR) for v in origin)


@pytest.mark.parametrize("profile", [Circle2DIR(40), RoundedRectangle2DIR(40, 30, 2)])
def test_other_exact_side_profiles(profile):
    """A circular tangent or rounded-rectangle side has an exact support plane.

    Given: A finite extrusion of one circle or rounded rectangle.
    When: The right datum is resolved.
    Then: The plane is exactly 20 mm from the profile origin.
    """
    owner = Shape3DIR(ExtrudeIR(profile, 12))
    assert Reference(owner, "right").frame().point == (20, 0, 0)


def test_literal_rotation_preserves_symbolic_datum_origin():
    """Apply the same rigid rotation as the backend around the authored pivot.

    Given: An extrusion with symbolic depth and translation.
    When: Rotate it about its authored pivot and resolve the local top.
    Then: The transformed origin retains its dependencies and the complete basis.
    """
    depth = ParameterIR("depth_mm", LiteralIR(12), "mm")
    shift = ParameterIR("shift_mm", LiteralIR(5), "mm")
    owner = Shape3DIR(ExtrudeIR(Rectangle2DIR(40, 30), depth))
    owner = owner.translated(shift, 0, 0).rotated(0, 90, 0)

    origin, basis = Reference(owner, "top").extrusion_datum()

    assert tuple(scalar_value(v) for v in origin) == (17, 0, 0)
    assert isinstance(origin[0], ScalarIR)
    assert basis.x == (0, 0, -1)
    assert basis.y == (0, 1, 0)
    assert basis.z == (1, 0, 0)


def test_symbolic_rotation_is_explicitly_unsupported():
    """Do not freeze a parameterized angular basis at the initial value.

    Given: An extrusion rotated by a named angle.
    When: Its top frame is requested.
    Then: The unqualified symbolic orientation is rejected explicitly.
    """
    angle = ParameterIR("angle_deg", LiteralIR(90), "deg")
    owner = Shape3DIR(ExtrudeIR(Rectangle2DIR(40, 30), 12)).rotated(0, angle, 0)
    with pytest.raises(ForgeError, match="Symbolic angular datum orientation"):
        Reference(owner, "top").extrusion_datum()


def test_literal_interval_caps():
    """Respect unequal signed extrusion bounds.

    Given: A YZ sketch extruded between -2 and +7 mm.
    When: Its left and right datums are resolved.
    Then: Their X coordinates are -2 and +7, respectively.
    """
    sketch = SketchIR("Base", Plane.YZ, (Rectangle2DIR(40, 30),))
    owner = Shape3DIR(ExtrudeIR(sketch, (-2, 7)))

    assert Reference(owner, "left").frame().point == (-2, 0, 0)
    assert Reference(owner, "right").frame().point == (7, 0, 0)


def test_joined_datum_is_current_not_historical():
    """Retain the maximum authored support of both union operands.

    Given: An XZ base joined to an attached guide with symbolic depth.
    When: Resolve current and historical cap datums.
    Then: The current back includes the guide and the original back does not.
    """
    depth = ParameterIR("depth_mm", LiteralIR(10), "mm")
    extension = ParameterIR("extension_mm", LiteralIR(3), "mm")
    base = Shape3DIR(
        ExtrudeIR(SketchIR("Base", Plane.XZ, (Rectangle2DIR(60, 40),)), depth)
    )
    guide = Shape3DIR(
        ExtrudeIR(
            SketchIR("Guide", Reference(base, "back"), (Rectangle2DIR(20, 10),)),
            extension,
        )
    )
    joined = Shape3DIR(BooleanIR(base, guide))

    origin, basis = Reference(joined, "back").extrusion_datum()

    assert tuple(scalar_value(v) for v in origin) == (0, 3, 0)
    assert isinstance(origin[1], ScalarIR)
    assert basis.z == (0, 1, 0)
    assert Reference(base, "back").frame().point == (0, 0, 0)
    assert Reference(joined, "front").frame().point == (0, -10, 0)


def test_current_cut_datum_does_not_inherit_the_left_bound():
    """A cut might remove all material at an outer plane; reject unsupported intent.

    Given: A cut capable of removing an original outer support.
    When: The current body top frame is requested.
    Then: No left-operand bound is silently substituted.
    """
    base = Shape3DIR(ExtrudeIR(Rectangle2DIR(40, 30), 12))
    tool = Shape3DIR(ExtrudeIR(Rectangle2DIR(40, 30), 4))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))

    with pytest.raises(ForgeError, match="Composite references"):
        Reference(cut, "top").frame()
