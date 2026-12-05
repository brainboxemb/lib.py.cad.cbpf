"""Pure native sheet rule, command and body response contracts."""

import pytest

from forge.backend.solidcraft.results import (
    validate_new_sheet_rule,
    validate_sheet_rule,
    validate_transition,
)
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.ir.model import ModelIR
from forge.ir.parameter import ParameterIR
from forge.ir.primitives2d.contour import LineSegmentIR
from forge.ir.primitives2d.open_chain import OpenChainIR, TangentArcSegmentIR
from forge.ir.primitives3d import BoxIR
from forge.ir.scalar import LiteralIR
from forge.ir.shape import ShapeIR
from forge.ir.sheet_metal import SheetBaseIR, SheetContourFlangeIR, SheetRuleIR
from forge.ir.sketch import Rectangle2DIR, SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Plane


def test_sheet_plan_binds_observed_sketch_and_explicit_rule():
    """Given: A symbolic sheet rule and one named closed blank.
    When: Plan sheet creation and bind an independently observed sketch.
    Then: Emit native rule and flange commands with exact scalar references.
    """
    thickness = ParameterIR("thickness_mm", LiteralIR(2))
    rule = SheetRuleIR("Rule", thickness, 2, 0.44)
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    root = ShapeIR(SheetBaseIR(blank, rule), name="Sheet")
    plan = ShapeTranslator().translate(ModelIR((root,)))
    assert len(plan) == 1
    assert plan[0].sheet.sketch is blank
    assert plan[0].sheet.rule.to_dict() == {
        "command": "sheet.manage_rules",
        "params": {
            "name": "Rule",
            "thickness": "thickness_mm",
            "bend_radius": 2,
            "k_factor": 0.44,
            "active": True,
        },
    }
    assert plan[0].command.bind_sketch(17).to_dict() == {
        "command": "sheet.flange",
        "params": {
            "type": "base",
            "sketch": 17,
            "rule": "Rule",
            "body_name": "Sheet",
        },
    }


def test_sheet_plan_rejects_multiple_roots_before_rule_execution():
    """Given: A sheet and another solid root with unqualified rule ownership.
    When: Plan the model without native execution.
    Then: Reject rather than mutate a document's implicit active rule.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = ShapeIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)))
    with pytest.raises(ForgeError, match="one standalone sheet root"):
        ShapeTranslator().translate(ModelIR((sheet, ShapeIR(BoxIR(5, 5, 5)))))


def test_native_sheet_rule_and_body_contracts_reject_wrong_observations():
    """Given: An exact native sheet creation plan and valid observed result.
    When: Validate rule and body response, then corrupt each identity.
    Then: Reject every inconsistent observation before ledger mutation.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = ShapeIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)), name="Sheet")
    step = ShapeTranslator().translate(ModelIR((sheet,)))[0]
    rule = step.sheet.rule
    response = {
        "rule": {"name": "Rule"},
        "values": {"thickness": 2, "bend_radius": 2, "k_factor": 0.5},
        "errors": [],
    }
    validate_sheet_rule(rule, response)
    for wrong in (
        {**response, "rule": {"name": "Other"}},
        {**response, "values": {"thickness": 3}},
        {**response, "errors": [{"feature": "Existing", "error": "failed"}]},
    ):
        with pytest.raises(ForgeError, match="native sheet rule"):
            validate_sheet_rule(rule, wrong)
    observed = {
        "bodies": ["Sheet"],
        "created_bodies": ["Sheet"],
        "changed_bodies": [],
        "removed_bodies": [],
        "feature": 11,
    }
    command = step.command.bind_sketch(17)
    args = {
        "target": None,
        "tool": None,
        "live": set(),
        "completed": set(),
        "expected_name": "Sheet",
        "native_owner": None,
    }
    transition = validate_transition(command, observed, **args)
    assert transition.identities == ("Sheet",)
    assert transition.feature == 11
    with pytest.raises(ForgeError, match="sheet feature identity"):
        validate_transition(command, {**observed, "feature": True}, **args)


def test_contour_plan_binds_ordered_observed_native_curves():
    """Given: A line, tangent arc and editable final straight segment.
    When: Bind the native line and completed sketch with observed identities.
    Then: Preserve the exact chain, distance expression and explicit rule.
    """
    height = ParameterIR("end_height_mm", LiteralIR(30))
    width = ParameterIR("width_mm", LiteralIR(50))
    chain = OpenChainIR(
        ((0, 0), (35, 0), (40, 5), (40, height)),
        (LineSegmentIR("a"), TangentArcSegmentIR("b"), LineSegmentIR("c")),
    )
    sketch = SketchIR("Contour", Plane.XZ, (), open_chain=chain)
    sheet = SheetContourFlangeIR(sketch, SheetRuleIR("Rule", 2.5, 2.5), width)
    (step,) = ShapeTranslator().translate(ModelIR((ShapeIR(sheet),)))
    assert step.sheet.sketch is sketch
    _, line, arc, end, _ = SketchTranslator().translate(sketch)
    assert line.to_dict()["params"]["points"] == [[0, 0], [35, 0]]
    assert arc.bind_curves({"a": "actual-line"}).to_dict() == {
        "command": "sketch.arc.tangent",
        "params": {
            "start": "actual-line.end",
            "curve": "actual-line",
            "end": [40, 5],
        },
    }
    assert end.to_dict()["params"]["points"] == [[40, 5], [40, "end_height_mm"]]
    with pytest.raises(KeyError):
        arc.bind_curves({})
    with pytest.raises(ValueError):
        step.command.bind_sketch(19, ("a", "a"))
    assert step.command.bind_sketch(19, ("c7", "a9", "l11")).to_dict() == {
        "command": "sheet.flange",
        "params": {
            "type": "contour",
            "sketch": 19,
            "rule": "Rule",
            "distance": "width_mm",
            "curves": ["c7", "a9", "l11"],
        },
    }


def test_sheet_rule_collision_does_not_authorize_native_rule_edit():
    """Given: A proposed rule name and a document's observed rule inventory.
    When: Validate a free name, a colliding name and malformed observations.
    Then: Permit only new rule creation, never an implicit existing-rule edit.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = ShapeIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)))
    (step,) = ShapeTranslator().translate(ModelIR((sheet,)))
    rule = step.sheet.rule
    validate_new_sheet_rule(
        rule, {"rules": [{"rule": {"name": "Other"}, "values": {}}]}
    )
    with pytest.raises(ForgeError, match="already exists"):
        validate_new_sheet_rule(
            rule, {"rules": [{"rule": {"name": "rule"}, "values": {}}]}
        )
    with pytest.raises(ForgeError, match="rule inventory"):
        validate_new_sheet_rule(rule, {"rules": [{}]})
