"""Neutral sheet blank and manufacturing rule contracts."""

import pytest

from cbpf.ir.model import ModelIR
from cbpf.ir.operations.history import is_pattern_source, operation_matches
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    SheetRuleIR,
)
from cbpf.ir.sketch import LineSegmentIR, PathIR, PathVertexIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Edges, Faces, Plane


def test_sheet_rule_parameter_roles_and_identity():
    """Given: Three independent editable rule declarations.
    When: Construct a sheet blank and resolve its model parameters.
    Then: Preserve exact authored identity and mm/mm/unitless roles.
    """
    t = ParameterIR("thickness_mm", LiteralIR(2))
    r = ParameterIR("radius_mm", LiteralIR(2))
    k = ParameterIR("k_factor", LiteralIR(0.44))
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    rule = SheetRuleIR("Rule", t, r, k)
    sheet = SheetBaseIR(blank, rule)
    model = ModelIR((Shape3DIR(sheet),))
    assert sheet.blank is blank
    assert rule.thickness is t
    assert rule.bend_radius is r
    assert rule.k_factor is k
    assert [(p.name, p.unit) for p in model.parameters] == [
        ("thickness_mm", "mm"),
        ("radius_mm", "mm"),
        ("k_factor", ""),
    ]
    assert sheet.to_dict()["type"] == "sheet_base"


@pytest.mark.parametrize("factor", [0, 1, -0.5, True, float("nan")])
def test_sheet_rule_rejects_invalid_k_factor(factor):
    """Given: A rule outside the existing production K-factor domain.
    When: Construct neutral sheet intent.
    Then: Reject before native execution.
    """
    with pytest.raises(ForgeError):
        SheetRuleIR("Rule", 2, 2, factor)


@pytest.mark.parametrize(
    "blank",
    [
        SketchIR("Empty", Plane.XY, ()),
        SketchIR("Side", Plane.XZ, (Rectangle2DIR(80, 40),)),
        SketchIR("Offset", Plane.XY, (Rectangle2DIR(80, 40),), offset=2),
        SketchIR("Multiple", Plane.XY, (Rectangle2DIR(80, 40), Rectangle2DIR(10, 10))),
    ],
)
def test_sheet_base_rejects_unqualified_sketch(blank):
    """Given: An invalid standalone sheet blank.
    When: Construct the sheet intent.
    Then: Reject instead of silently constructing a solid extrusion.
    """
    with pytest.raises(ForgeError, match="standalone closed XY"):
        SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2))


def test_sheet_continuation_angle_and_height_units():
    """Given: A sheet and independent angle and height parameters.
    When: Build a neutral fold and edge flange history.
    Then: Keep the receiver chain and degree/length roles.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    angle = ParameterIR("angle_deg", LiteralIR(90))
    height = ParameterIR("height_mm", LiteralIR(20))
    folded = Shape3DIR(SheetFoldIR(blank, ((20, -20), (20, 20)), angle))
    flange = SheetEdgeFlangeIR(folded, ((20, 0, 20),), height, angle)
    model = ModelIR((Shape3DIR(flange),))
    assert flange.source is folded
    assert not is_pattern_source(folded)
    assert not is_pattern_source(Shape3DIR(flange))
    assert flange.angle is angle
    assert [(p.name, p.unit) for p in model.parameters] == [
        ("angle_deg", "deg"),
        ("height_mm", "mm"),
    ]


@pytest.mark.parametrize("angle", [0, 180, -180, True, float("nan")])
def test_sheet_fold_invalid_angle(angle):
    """Given: A valid sheet and an invalid bend angle.
    When: Author a fixed-point fold.
    Then: Reject the invalid domain before native execution.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    with pytest.raises(ForgeError):
        SheetFoldIR(blank, ((20, -20), (20, 20)), angle)


@pytest.mark.parametrize("edges", [(), ((40, 0),), ((40, 0, True),)])
def test_sheet_edge_flange_requires_fixed_xyz(edges):
    """Given: A valid sheet and malformed edge picks.
    When: Construct edge flange intent.
    Then: Reject missing or nonnumeric XYZ coordinates.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    with pytest.raises(ForgeError):
        SheetEdgeFlangeIR(blank, edges, 20)


def test_sheet_additional_continuations_keep_scalar_roles():
    """Given: A typed blank and separate manufacturing parameters.
    When: Author hem and perforation operations.
    Then: Preserve positive dimension identities and length roles.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    length = ParameterIR("length_mm", LiteralIR(12))
    diameter = ParameterIR("diameter_mm", LiteralIR(5))
    hem = Shape3DIR(SheetHemIR(blank, ((40, 0, 2),), length))
    intent = SheetPerforateIR(hem, diameter, 10)
    model = ModelIR((Shape3DIR(intent),))
    assert intent.source is hem
    perforated = Shape3DIR(intent)
    (matched,) = operation_matches(perforated, hem)
    assert matched is hem
    assert not is_pattern_source(hem)
    assert not is_pattern_source(perforated)
    assert intent.diameter is diameter
    assert intent.pattern == "staggered"
    assert intent.to_dict()["type"] == "sheet_perforate"
    assert [(p.name, p.unit) for p in model.parameters] == [
        ("length_mm", "mm"),
        ("diameter_mm", "mm"),
    ]


def test_sheet_path_rejects_closed_profile():
    """Given: A typed sheet and a closed rather than open path.
    When: Construct the neutral path flange intent.
    Then: Reject before backend lowering.
    """
    profile = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    blank = Shape3DIR(SheetBaseIR(profile, SheetRuleIR("Rule", 2, 2)))
    with pytest.raises(ForgeError, match="line-only"):
        SheetPathFlangeIR(blank, (40, 0, 2), profile)


@pytest.mark.parametrize("pattern", ["hex", "", None])
def test_sheet_perforate_rejects_invalid_pattern(pattern):
    """Given: A typed sheet and unsupported pattern vocabulary.
    When: Construct manufacturing perforation intent.
    Then: Reject the invalid pattern without a native operation.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(60, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    with pytest.raises(ForgeError, match="pattern"):
        SheetPerforateIR(blank, 5, 10, pattern=pattern)


def test_sheet_cardinal_edge_intent():
    """Given: A typed blank and two existing cardinal edge selectors.
    When: Author flange and hem without native topology.
    Then: Preserve the selector union and exact receiver chain.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    pair = Edges.from_anchor(Anchor.TOP + Anchor.RIGHT)
    union = pair + Edges.between(Faces.TOP, Faces.LEFT)
    flange = SheetEdgeFlangeIR(blank, union, 20)
    folded = Shape3DIR(flange)
    hem = SheetHemIR(folded, pair, 12)
    assert flange.edges is union
    assert hem.edges is pair
    assert hem.source is folded
    assert flange.to_dict()["edges"] == union.to_dict()


@pytest.mark.parametrize(
    "edges",
    [
        Edges.ALL,
        Edges.from_profile("side"),
        Edges.between(Faces.INNER_TOP, Faces.RIGHT),
        Edges.between(Faces.TOP, Faces.RIGHT) + Edges.VERTICAL,
    ],
)
def test_sheet_rejects_unqualified_edge_kinds(edges):
    """Given: Existing edge selectors outside the cardinal sheet slice.
    When: Author flange or hem.
    Then: Reject before native translation instead of guessing an edge.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    for operation in (SheetEdgeFlangeIR, SheetHemIR):
        with pytest.raises(ForgeError, match="cardinal sheet edge pairs"):
            operation(blank, edges, 12)


def test_sheet_path_flange_identity_does_not_imply_pattern_eligibility():
    """Given: A sheet and a valid open path flange.
    When: Match its exact operation result.
    Then: Identify the operation without admitting it as a pattern seed.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    path = SketchIR(
        "Path",
        Plane.XZ,
        (
            PathIR(
                (
                    PathVertexIR((40, 2)),
                    PathVertexIR((40, 14)),
                ),
                (LineSegmentIR("path1"),),
                closed=False,
            ),
        ),
    )
    flange = Shape3DIR(SheetPathFlangeIR(blank, (40, 0, 2), path, 3))
    (matched,) = operation_matches(flange, flange)
    assert matched is flange
    assert not is_pattern_source(flange)


@pytest.mark.verifies("VER-SHAPE-SHEET-ROLES", id="TEST-SHAPE-SHEET-ROLES")
def test_sheet_origin_uses_common_operation_collection():
    """Given: A sheet blank, fold, flange, hem and perforation.
    When: Resolve the original profile and inspect the operation roles.
    Then: Preserve the exact blank, rule, selection and receiver identities.
    """
    profile = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    rule = SheetRuleIR("Rule", 2, 2)
    blank = Shape3DIR(SheetBaseIR(profile, rule))
    folded = Shape3DIR(SheetFoldIR(blank, ((20, -20), (20, 20)), 90))
    edges = Edges.from_anchor(Anchor.TOP + Anchor.RIGHT)
    flange = Shape3DIR(SheetEdgeFlangeIR(folded, edges, 20))
    hem = Shape3DIR(SheetHemIR(flange, edges, 12))
    result = Shape3DIR(SheetPerforateIR(hem, 5, 10))
    snapshots = (blank, folded, flange, hem, result)
    assert tuple(map(id, result.operations.source_path("profile"))) == tuple(
        map(id, reversed(snapshots))
    )
    assert tuple(map(id, result.operations.ordered())) == tuple(
        id(node.producer) for node in snapshots
    )
    assert blank.producer.operands().by_role("profile")[0] is profile
    assert blank.producer.operands().by_role("rule")[0] is rule
    assert flange.producer.operands().by_role("receiver")[0] is folded
    assert flange.producer.operands().by_role("selection")[0] is edges
