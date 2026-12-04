"""Neutral standard-plane cap datums retain signed scalar extent and owner."""

import pytest

from forge.ir import ExtrudeIR, Rectangle2DIR, ShapeIR, SketchIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR, ScalarIR, scalar_value
from forge.ir.shape import Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Direction, Plane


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
    owner = ShapeIR(ExtrudeIR(sketch, distance, direction))

    for name, extent, outward in (
        (positive, extents[1], sign),
        (negative, extents[0], -sign),
    ):
        reference = Reference(owner, name)
        origin, frame = reference.extrusion_cap()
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
    owner = ShapeIR(ExtrudeIR(sketch, depth)).translated(0, shift, 0)

    origin, basis = Reference(owner, "front").extrusion_cap()

    assert isinstance(origin[1], ScalarIR)
    assert scalar_value(origin[1]) == -7
    assert basis.z == (0, -1, 0)


def test_side_datum_is_not_frozen_from_initial_profile():
    """Reject the not-yet-defined side bound explicitly.

    Given: An XZ extrusion with finite depth.
    When: A side (top) datum is requested.
    Then: The operation fails rather than silently inventing a numeric support.
    """
    sketch = SketchIR("Base", Plane.XZ, (Rectangle2DIR(40, 30),))
    owner = ShapeIR(ExtrudeIR(sketch, 12))

    with pytest.raises(ForgeError, match="side datums"):
        Reference(owner, "top").extrusion_cap()


def test_literal_interval_caps():
    """Respect unequal signed extrusion bounds.

    Given: A YZ sketch extruded between -2 and +7 mm.
    When: Its left and right datums are resolved.
    Then: Their X coordinates are -2 and +7, respectively.
    """
    sketch = SketchIR("Base", Plane.YZ, (Rectangle2DIR(40, 30),))
    owner = ShapeIR(ExtrudeIR(sketch, (-2, 7)))

    assert Reference(owner, "left").frame().point == (-2, 0, 0)
    assert Reference(owner, "right").frame().point == (7, 0, 0)
