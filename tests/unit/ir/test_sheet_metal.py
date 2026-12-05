"""Neutral sheet blank and manufacturing rule contracts."""

import pytest

from forge.ir.model import ModelIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.ir.shape import ShapeIR
from forge.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from forge.ir.sketch import Rectangle2DIR, SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Plane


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
    model = ModelIR((ShapeIR(sheet),))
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
        SketchIR(
            "Multiple", Plane.XY, (Rectangle2DIR(80, 40), Rectangle2DIR(10, 10))
        ),
    ],
)
def test_sheet_base_rejects_unqualified_sketch(blank):
    """Given: An invalid standalone sheet blank.
    When: Construct the sheet intent.
    Then: Reject instead of silently constructing a solid extrusion.
    """
    with pytest.raises(ForgeError, match="standalone closed XY"):
        SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2))
