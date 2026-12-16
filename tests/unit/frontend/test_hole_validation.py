"""Direct validation of public hole dimensions, extents and receiver identity."""

import pytest

from cbpf import (
    Box,
    CounterboreHole,
    CountersinkHole,
    Edges,
    ForgeError,
    Hole,
    Parameter,
    ThreadedHole,
)
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value


@pytest.mark.parametrize("d", [0, -1, True])
@pytest.mark.verifies("VER-DRILL-BAD-DIAMETER", id="TEST-DRILL-BAD-DIAMETER")
def test_invalid_hole_diameter(d):
    """Given: Three invalid diameter values.
    When: Construct a public Hole with each diameter.
    Then: Reject every invalid diameter with ForgeError.
    """
    with pytest.raises(ForgeError):
        Hole(d=d)


@pytest.mark.verifies("VER-DRILL-RADIUS", id="TEST-DRILL-RADIUS")
def test_radius_alternatives_and_symbolic_identity():
    """Given: Equivalent radius and diameter inputs for the four Hole types.
    When: Compare their declarations and apply a symbolic radius to a plate.
    Then: Equivalent declarations agree and the named radius remains editable.
    """
    assert Hole(r=3) == Hole(d=6)
    assert CounterboreHole(
        r=3, counterbore_r=6, counterbore_depth=3
    ) == CounterboreHole(d=6, counterbore_d=12, counterbore_depth=3)
    assert CountersinkHole(r=3, countersink_r=6) == CountersinkHole(
        d=6, countersink_d=12
    )
    assert ThreadedHole(thread="M6", r=2.5) == ThreadedHole(thread="M6", d=5)
    assert ThreadedHole(thread="M6").diameter is None
    plate = Box(60, 40, 10)
    drilled = plate + Hole(r=Parameter("bore_r_mm", 3)).on(plate.top)
    model = ModelIR((drilled.to_ir(),))
    assert [parameter.name for parameter in model.parameters] == ["bore_r_mm"]
    assert scalar_value(drilled.to_ir().geometry.diameter) == 6


@pytest.mark.parametrize(
    ("constructor", "kwargs"),
    [
        (Hole, {}),
        (Hole, {"d": 6, "r": 3}),
        (Hole, {"r": True}),
        (CounterboreHole, {"d": 6, "counterbore_depth": 3}),
        (
            CounterboreHole,
            {
                "d": 6,
                "counterbore_d": 12,
                "counterbore_r": 6,
                "counterbore_depth": 3,
            },
        ),
        (CountersinkHole, {"d": 6, "countersink_d": 12, "countersink_r": 6}),
        (ThreadedHole, {"thread": "M6", "d": 5, "r": 2.5}),
    ],
)
@pytest.mark.verifies("VER-DRILL-BAD-SIZE", id="TEST-DRILL-BAD-SIZE")
def test_invalid_radius_alternatives(constructor, kwargs):
    """Given: Missing, conflicting or invalid radius and diameter alternatives.
    When: Construct each public Hole type with the invalid arguments.
    Then: Reject every invalid combination with ForgeError.
    """
    with pytest.raises(ForgeError):
        constructor(**kwargs)


@pytest.mark.verifies("VER-DRILL-AFTER-FILLET", id="TEST-DRILL-AFTER-FILLET")
def test_hole_application_after_fillet_preserves_exact_receiver():
    """Given: A filleted plate and a Hole placed on its top face.
    When: Apply the Hole and attempt unsupported operators.
    Then: Retain the exact receiver and local face; reject the other operators.
    """
    plate = Box(60, 40, 10).fillet(2, edges=Edges.VERTICAL)
    placed = Hole(r=3).on(plate.top)
    drilled = plate + placed
    intent = drilled.to_ir().geometry
    assert intent.source is plate.to_ir()
    assert intent.face.owner is plate.to_ir()
    assert intent.face.local
    assert intent.to_dict()["face_frame"] == "local"
    with pytest.raises(ForgeError, match="using"):
        plate - placed
    with pytest.raises(TypeError):
        plate | placed


@pytest.mark.verifies("VER-DRILL-API-OWNER", id="TEST-DRILL-API-OWNER")
def test_hole_family_is_owned_by_primitives3d():
    """Given: The four public Hole constructors.
    When: Inspect their identity in the primitives3d module.
    Then: Each public constructor belongs to the expected frontend module.
    """
    from cbpf.frontend import primitives3d

    for constructor in (Hole, CounterboreHole, CountersinkHole, ThreadedHole):
        assert constructor is getattr(primitives3d, constructor.__name__)
        assert constructor.__module__ == "cbpf.frontend.primitives3d.hole"


@pytest.mark.parametrize(
    ("constructor", "options"),
    [
        (Hole, {"d": 6}),
        (CounterboreHole, {"d": 6, "counterbore_d": 12, "counterbore_depth": 2}),
        (CountersinkHole, {"d": 6, "countersink_d": 12}),
        (ThreadedHole, {"thread": "M6"}),
    ],
)
@pytest.mark.verifies("VER-DRILL-EXTENT", id="TEST-DRILL-EXTENT")
def test_extent_contract_across_hole_family(constructor, options):
    """Given: Each public Hole constructor with valid size options.
    When: Compare the default and explicit extents and try invalid combinations.
    Then: Equivalent extents agree and invalid combinations raise ForgeError.
    """
    assert constructor(**options) == constructor(**options, through_all=True)
    assert constructor(**options, depth=8) == constructor(
        **options, depth=8, through_all=False
    )
    for invalid in (
        {"depth": 8, "through_all": True},
        {"through_all": False},
        {"through_all": 1},
        {"depth": 0},
    ):
        with pytest.raises(ForgeError):
            constructor(**options, **invalid)


@pytest.mark.parametrize(
    ("constructor", "options"),
    [
        (Hole, {"d": 6}),
        (CounterboreHole, {"d": 6, "counterbore_d": 12, "counterbore_depth": 2}),
        (CountersinkHole, {"d": 6, "countersink_d": 12}),
        (ThreadedHole, {"thread": "M6"}),
    ],
)
@pytest.mark.verifies("VER-DRILL-TIP-INPUT", id="TEST-DRILL-TIP-INPUT")
def test_drill_point_contract(constructor, options):
    """Given: Each hole family with a blind depth.
    When: Author an optional included point angle.
    Then: Preserve the angle and reject invalid or through-all requests.
    """
    assert constructor(**options, depth=10).tip_angle_deg is None
    for angle in (118, 135, 180):
        assert constructor(
            **options, depth=10, tip_angle_deg=angle
        ).tip_angle_deg == angle
    for angle in (True, 0, 0.115, -1, 181, float("inf"), float("nan")):
        with pytest.raises(ForgeError):
            constructor(**options, depth=10, tip_angle_deg=angle)
    with pytest.raises(ForgeError):
        constructor(**options, tip_angle_deg=118)
    plate = Box(60, 40, 30)
    point = Parameter("point_deg", 118)
    hole = constructor(**options, depth=10, tip_angle_deg=point)
    drilled = plate + hole.on(plate.top)
    model = ModelIR((drilled.to_ir(),))
    assert [parameter.name for parameter in model.parameters] == ["point_deg"]
    assert scalar_value(drilled.to_ir().geometry.tip_angle_deg) == 118
