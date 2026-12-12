"""Taper intent and existing straight extrusion compatibility."""

import pytest

from cbpf import (
    Anchor,
    Close,
    Circle2D,
    Direction,
    ForgeError,
    LineTo,
    Parameter,
    Path2D,
    Rectangle2D,
    Right,
    Sketch,
    Start,
    TaperedBox,
)
from cbpf.ir import ModelIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import BooleanIR, Reference
from cbpf.ir.sketch import SketchIR


@pytest.mark.verifies("VER-EXTRUDE-TAPER-PLAN", id="TEST-EXTRUDE-TAPER-PLAN")
@pytest.mark.parametrize("explicit", [False, True])
def test_taper_angular_dependency(explicit):
    """Given: A rectangle and editable initial zero draft.
    When: Author via a profile or explicit sketch and plan the extrusion.
    Then: The angular expression survives; ordinary zero remains omitted.
    """
    angle = Parameter("draft_deg", 0)
    if explicit:
        with Sketch("Profile") as sketch:
            Rectangle2D(60, 40)
        shape = sketch.extrude(10, dir=Direction.NEGATIVE, taper_deg=angle)
    else:
        shape = Rectangle2D(60, 40).extrude(10, dir=Direction.NEGATIVE, taper_deg=angle)
    model = ModelIR((shape.to_ir(),))
    assert [(p.name, p.unit) for p in model.parameters] == [("draft_deg", "deg")]
    geometry = shape.to_ir().geometry
    assert isinstance(geometry, ExtrudeIR)
    assert geometry.to_dict()["taper_deg"] == angle.ir.to_dict()
    assert geometry.direction is Direction.NEGATIVE

    straight = Rectangle2D(60, 40).extrude(10).to_ir().geometry
    zero = Rectangle2D(60, 40).extrude(10, taper_deg=0).to_ir().geometry
    assert isinstance(straight, ExtrudeIR) and isinstance(zero, ExtrudeIR)
    assert straight.to_dict() == zero.to_dict()
    assert "taper_deg" not in straight.to_dict()


@pytest.mark.verifies("VER-EXTRUDE-TAPER-PLAN", id="TEST-EXTRUDE-TAPER-INVALID")
@pytest.mark.parametrize(
    ("distance", "direction", "angle"),
    [
        (10, None, 90),
        (10, None, -90),
        (10, None, True),
        (10, None, float("nan")),
        (10, Direction.BOTH, 5),
        ((-5, 5), None, 5),
    ],
)
def test_invalid_taper(distance, direction, angle):
    """Given: An invalid angle or unqualified extent.
    When: Author a tapered circle.
    Then: A structured diagnostic rejects it before CAD execution.
    """
    with pytest.raises(ForgeError, match="Expected finite taper"):
        Circle2D(d=20).extrude(distance, dir=direction, taper_deg=angle)


@pytest.mark.verifies("VER-EXTRUDE-TAPER-PLAN", id="TEST-EXTRUDE-TAPER-UNIT")
def test_taper_length_parameter_is_rejected():
    """Given: A length parameter used as a draft angle.
    When: Resolve the model parameter roles.
    Then: Unit validation rejects the mismatched dimension.
    """
    shape = Circle2D(d=20).extrude(10, taper_deg=Parameter("length_mm", 5))
    with pytest.raises(ForgeError, match="requires 'deg'"):
        ModelIR((shape.to_ir(),))


@pytest.mark.verifies("VER-TAPERED-BOX-PLAN", id="TEST-TAPERED-BOX-PLAN")
@pytest.mark.parametrize(
    ("anchor", "origin"),
    [
        (Anchor.BOTTOM, (0, 0, 0)),
        (Anchor.CENTER, (0, 0, -10)),
        (Anchor.FRONT_TOP_RIGHT, (-30, 20, -20)),
    ],
)
def test_tapered_box_authored_anchor(anchor, origin):
    """Given: A symbolic tapered box at three outer anchors.
    When: Inspect the neutral lower and upper extrusion intents.
    Then: Preserve the exact receiver, authored origin and symbolic dependencies.
    """
    height = Parameter("height_mm", 20)
    inset = Parameter("inset_mm", 2)
    result = TaperedBox(60, 40, height, from_z=5, inset=inset, anchor=anchor)
    intent = result.to_ir()
    assert intent.origin_position() == (0, 0, 0)
    join = intent.geometry
    assert isinstance(join, BooleanIR)
    lower = join.left.geometry
    upper = join.right.geometry
    assert isinstance(lower, ExtrudeIR) and isinstance(upper, ExtrudeIR)
    assert isinstance(lower.source, SketchIR)
    assert lower.source.origin is not None
    assert tuple(map(scalar_value, lower.source.origin)) == origin
    assert isinstance(upper.source, SketchIR)
    assert isinstance(upper.source.plane, Reference)
    assert upper.source.plane.owner is join.left
    assert scalar_value(upper.distance) == 15
    assert scalar_value(upper.taper_deg) == pytest.approx(-7.59464336859)
    model = ModelIR((intent,))
    assert {p.name for p in model.parameters} == {"height_mm", "inset_mm"}


@pytest.mark.verifies("VER-TAPERED-BOX-PLAN", id="TEST-TAPERED-BOX-INVALID")
@pytest.mark.parametrize(("from_z", "inset"), [(0, 2), (20, 2), (5, 0), (5, 20)])
def test_tapered_box_invalid_dimensions(from_z, inset):
    """Given: A nonpositive or degenerate transition or inset.
    When: Construct a tapered box.
    Then: Raise a structured authoring error.
    """
    with pytest.raises(ForgeError):
        TaperedBox(60, 40, 20, from_z=from_z, inset=inset)


@pytest.mark.verifies("VER-EXTRUDE-TAPER-PLAN", id="TEST-EXTRUDE-TAPER-CONTOUR")
def test_straight_contour_taper_intent():
    """Given: A closed trapezoid and a symbolic draft angle.
    When: Extrude the sketch with taper.
    Then: Retain the original contour and angular parameter in neutral IR.
    """
    angle = Parameter("draft_deg", -2)
    with Sketch("Trapezoid") as sketch:
        Path2D([Start(-5, 0), Right(10), LineTo(3, 3), LineTo(-3, 3), Close()])
    shape = sketch.extrude(8, taper_deg=angle)
    geometry = shape.to_ir().geometry
    assert isinstance(geometry, ExtrudeIR)
    assert geometry.source is sketch.to_ir()
    assert geometry.to_dict()["taper_deg"] == angle.ir.to_dict()
    assert [(p.name, p.unit) for p in ModelIR((shape.to_ir(),)).parameters] == [
        ("draft_deg", "deg")
    ]


@pytest.mark.verifies("VER-EXTRUDE-TAPER-PLAN", id="TEST-EXTRUDE-TAPER-ROUNDED-CONTOUR")
def test_rounded_contour_taper_stays_excluded():
    """Given: A closed contour with an explicit corner radius.
    When: Request a nonzero taper.
    Then: Refuse the profile at definition time.
    """
    with Sketch("Rounded") as sketch:
        Path2D([
            Start(-5, 0, radius=0.2), Right(10),
            LineTo(3, 3), LineTo(-3, 3), Close(),
        ])
    with pytest.raises(ForgeError, match="Expected finite taper"):
        sketch.extrude(8, taper_deg=-2)
