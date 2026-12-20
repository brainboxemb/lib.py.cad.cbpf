"""Pure native sheet rule, command and body response contracts."""

import pytest

from cbpf.backend.solidcraft.results import (
    allocate_component_sheet_rule,
    validate_new_sheet_rule,
    validate_sheet_perforation,
    validate_sheet_rule,
    validate_transition,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.ir.component import ComponentIR, OccurrenceIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.path import (
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.primitives3d.hole import CounterboreIR, Depth, HoleIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BodyRotateIR, BooleanIR, Move3DIR, Shape3DIR
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    SheetRuleIR,
)
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


def test_sheet_plan_binds_observed_sketch_and_explicit_rule():
    """Given: A symbolic sheet rule and one named closed blank.
    When: Plan sheet creation and bind an independently observed sketch.
    Then: Emit native rule and flange commands with exact scalar references.
    """
    thickness = ParameterIR("thickness_mm", LiteralIR(2))
    rule = SheetRuleIR("Rule", thickness, 2, 0.44)
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    root = Shape3DIR(SheetBaseIR(blank, rule), name="Sheet")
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
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)))
    with pytest.raises(ForgeError, match="one standalone sheet root"):
        ShapeTranslator().translate(ModelIR((sheet, Shape3DIR(BoxIR(5, 5, 5)))))


def test_native_sheet_rule_and_body_contracts_reject_wrong_observations():
    """Given: An exact native sheet creation plan and valid observed result.
    When: Validate rule and body response, then corrupt each identity.
    Then: Reject every inconsistent observation before ledger mutation.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)), name="Sheet")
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
    chain = PathIR(
        (
            PathVertexIR((0, 0)),
            PathVertexIR((35, 0)),
            PathVertexIR((40, 5)),
            PathVertexIR((40, height)),
        ),
        (LineSegmentIR("a"), TangentArcSegmentIR("b"), LineSegmentIR("c")),
        closed=False,
    )
    sketch = SketchIR("Contour", Plane.XZ, (chain,))
    sheet = SheetContourFlangeIR(sketch, SheetRuleIR("Rule", 2.5, 2.5), width)
    (step,) = ShapeTranslator().translate(ModelIR((Shape3DIR(sheet),)))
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
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)))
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


def test_fold_plan_binds_actual_receiver_and_line():
    """Given: A named sheet and one associative straight fold sketch.
    When: Lower and bind the actual body, sketch and curve IDs.
    Then: Use one sheet rule and preserve exact native receiver and angle.
    """
    sheet = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        ),
        name="Sheet",
    )
    line = SketchIR(
        "Fold line",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((20, -20)),
                    PathVertexIR((20, 20)),
                ),
                (LineSegmentIR("line1"),),
                closed=False,
            ),
        ),
    )
    angle = ParameterIR("angle_deg", LiteralIR(90))
    folded = Shape3DIR(SheetFoldIR(sheet, line, angle, (-30, 0)), name="Sheet")
    plan = ShapeTranslator().translate(ModelIR((folded,)))
    assert len(plan) == 2
    assert plan[0].sheet is not None
    assert plan[1].sheet is None and plan[1].target == 0
    assert plan[1].sheet_continuation_sketch is line
    command = plan[1].command.bind("actual-sheet", None).bind_sketch(17, "curve9")
    assert command.to_dict() == {
        "command": "sheet.fold",
        "params": {
            "body": "actual-sheet",
            "angle": "angle_deg",
            "position": "centerline",
            "flip": False,
            "fixed": [-30, 0, 0],
            "sketch": 17,
            "curve": "curve9",
        },
    }


def test_edge_flange_plan_preserves_exact_receiver_and_defaults():
    """Given: A fixed-point fold and a subsequent edge flange.
    When: Plan the complete linear sheet history.
    Then: Bind the preceding receiver and omit unprovided native options.
    """
    sheet = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    folded = Shape3DIR(SheetFoldIR(sheet, ((20, -20), (20, 20))))
    height = ParameterIR("height_mm", LiteralIR(20))
    root = Shape3DIR(SheetEdgeFlangeIR(folded, ((20, 0, 20),), height))
    plan = ShapeTranslator().translate(ModelIR((root,)))
    assert [step.target for step in plan] == [None, 0, 1]
    assert sum(step.sheet is not None for step in plan) == 1
    assert plan[1].command.bind("sheet", None).to_dict()["params"]["points"] == [
        [20, -20, 0],
        [20, 20, 0],
    ]
    assert plan[2].command.bind("sheet", None).to_dict() == {
        "command": "sheet.flange",
        "params": {
            "type": "edge",
            "body": "sheet",
            "edges": [[20, 0, 20]],
            "height": "height_mm",
            "angle": 90,
        },
    }
    negative = Shape3DIR(SheetEdgeFlangeIR(sheet, ((40, 0, 2),), 20, -90))
    with pytest.raises(ForgeError, match="positive angle"):
        ShapeTranslator().translate(ModelIR((negative,)))


def test_sheet_continuation_requires_exact_changed_body():
    """Given: A bound fold command and actual target name.
    When: Validate valid and conflicting native transition observations.
    Then: Accept exactly one changed receiver and valid feature identity.
    """
    sheet = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    folded = Shape3DIR(SheetFoldIR(sheet, ((20, -20), (20, 20))))
    command = (
        ShapeTranslator().translate(ModelIR((folded,)))[1].command.bind("Sheet", None)
    )
    observed = {
        "bodies": ["Sheet"],
        "created_bodies": [],
        "changed_bodies": ["Sheet"],
        "removed_bodies": [],
        "feature": 11,
    }
    args = {
        "target": "Sheet",
        "tool": None,
        "live": {"Sheet"},
        "completed": set(),
        "expected_name": None,
        "native_owner": None,
    }
    transition = validate_transition(command, observed, **args)
    assert transition.identities == ("Sheet",)
    assert transition.feature == 11
    for wrong in (
        {**observed, "changed_bodies": []},
        {**observed, "feature": True},
        {**observed, "bodies": ["Sheet", "Other"], "created_bodies": ["Other"]},
    ):
        with pytest.raises(ForgeError):
            validate_transition(command, wrong, **args)


def test_new_sheet_commands_preserve_receiver_and_defaults():
    """Given: A typed sheet, hem, straight path and perforation history.
    When: Lower and bind the actual receiver and sketch.
    Then: Keep exact commands and omit only unprovided native defaults.
    """
    sheet = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    hem = Shape3DIR(SheetHemIR(sheet, ((40, 0, 2),), 12, 4))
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
    flange = Shape3DIR(SheetPathFlangeIR(hem, (40, 0, 2), path, 3))
    final = Shape3DIR(SheetPerforateIR(flange, 5, 10))
    plan = ShapeTranslator().translate(ModelIR((final,)))
    assert [step.target for step in plan] == [None, 0, 1, 2]
    assert sum(step.sheet is not None for step in plan) == 1
    assert plan[1].command.bind("Sheet", None).to_dict() == {
        "command": "sheet.hem",
        "params": {"body": "Sheet", "edges": [[40, 0, 2]], "length": 12, "gap": 4},
    }
    assert plan[2].sheet_continuation_sketch is path
    command = plan[2].command.bind("Sheet", None)
    with pytest.raises(ValueError):
        command.bind_sketch(19, ("a", "a"))
    assert command.bind_sketch(19, ("actual-line",)).to_dict() == {
        "command": "sheet.path_flange",
        "params": {
            "body": "Sheet",
            "edge": [40, 0, 2],
            "radius": 3,
            "sketch": 19,
            "curves": ["actual-line"],
        },
    }
    assert plan[3].command.bind("Sheet", None).to_dict() == {
        "command": "sheet.perforate",
        "params": {"body": "Sheet", "diameter": 5, "pitch": 10},
    }
    invalid = Shape3DIR(SheetPerforateIR(sheet, 10, 5))
    with pytest.raises(ForgeError, match="pitch must exceed"):
        ShapeTranslator().translate(ModelIR((invalid,)))


def test_perforation_requires_metadata_only_effect_and_new_field():
    """Given: Native annotation intent and the exact existing sheet.
    When: Validate body effects and observed flat-pattern fields.
    Then: Require retained identity, exact feature and manufacturing metadata.
    """
    sheet = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(60, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    root = Shape3DIR(SheetPerforateIR(sheet, 5, 10, pattern="square"))
    command = (
        ShapeTranslator().translate(ModelIR((root,)))[1].command.bind("Sheet", None)
    )
    observed = {
        "bodies": ["Sheet"],
        "created_bodies": [],
        "changed_bodies": [],
        "removed_bodies": [],
        "feature": 11,
    }
    args = {
        "target": "Sheet",
        "tool": None,
        "live": {"Sheet"},
        "completed": set(),
        "expected_name": None,
        "native_owner": None,
    }
    transition = validate_transition(command, observed, **args)
    assert transition.identities == ("Sheet",)
    assert transition.feature == 11
    for wrong in (
        {**observed, "changed_bodies": ["Sheet"]},
        {**observed, "bodies": ["Sheet", "Other"]},
        {**observed, "feature": True},
    ):
        with pytest.raises(ForgeError):
            validate_transition(command, wrong, **args)
    before = {"body": "Sheet", "perforations": []}
    field = {
        "feature": 11,
        "diameter": 5,
        "pitch": 10,
        "margin": 5,
        "pattern": "square",
        "count": 15,
        "open_area_mm2": 294.524311274,
    }
    after = {"body": "Sheet", "perforations": [field]}
    validate_sheet_perforation(command, 11, before, after)
    for wrong in (
        {**after, "body": "Other"},
        before,
        {**after, "perforations": [{**field, "feature": 12}]},
        {**after, "perforations": [{**field, "diameter": 6}]},
        {**after, "perforations": [{**field, "open_area_mm2": 0}]},
    ):
        with pytest.raises(ForgeError):
            validate_sheet_perforation(command, 11, before, wrong)


def test_sheet_cut_pattern_fold_reuses_direct_feature_plan():
    """Given: A flat blank and two disjoint physical through cuts.
    When: Pattern that exact applied extrusion, then fold the same sheet.
    Then: Plan one linear receiver with one observed cut feature source.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 120),)),
            SheetRuleIR("Rule", 2, 2),
        ),
        name="Sheet",
    )
    sketch = SketchIR(
        "Openings",
        Plane.XY,
        (Circle2DIR(4, (-15, -40)), Circle2DIR(4, (-15, -30))),
        offset=2,
    )
    tool = Shape3DIR(ExtrudeIR(sketch, -4))
    cut = Shape3DIR(BooleanIR(blank, tool, "cut"))
    pattern = Shape3DIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (1, 2),
            (10, 40),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    root = Shape3DIR(SheetFoldIR(pattern, ((20, -60), (20, 60)), 90))
    steps = ShapeTranslator().translate(ModelIR((root,)))
    assert len(steps) == 4
    assert [step.target for step in steps] == [None, 0, 1, 2]
    assert all(step.tool is None for step in steps)
    assert steps[0].sheet.sketch is blank.geometry.blank
    assert steps[1].extrusion.sketch is sketch
    assert steps[1].command.operation == "cut"
    assert steps[1].pattern_source
    assert steps[2].command.feature_sources == (1,)
    assert steps[3].command.bind("Sheet", None).to_dict()["command"] == "sheet.fold"


@pytest.mark.parametrize("operation", ["join", "intersect", "cut"])
def test_sheet_rejects_unqualified_solid_boolean(operation):
    """Given: An existing sheet and an independent solid tool.
    When: Compose and try to fold that result.
    Then: Reject before any native execution or sheet rule mutation.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    result = Shape3DIR(BooleanIR(blank, Shape3DIR(BoxIR(5, 5, 5)), operation))
    with pytest.raises(ForgeError, match="existing sheet material"):
        SheetFoldIR(result, ((20, -20), (20, 20)))
    with pytest.raises(ForgeError, match="one standalone sheet root"):
        ShapeTranslator().translate(ModelIR((result,)))


def test_component_sheet_scope_preserves_linear_local_history():
    """Given: A sheet component, a linked copy and a separate solid component.
    When: Preflight the assembly and plan the sheet definition locally.
    Then: Preserve the native receiver and reject mixed raw sheet roots.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)))
    folded = Shape3DIR(SheetFoldIR(sheet, ((20, -20), (20, 20))))
    part = ComponentIR("Sheet part", (folded,))
    copy = OccurrenceIR(part)
    other = ComponentIR("Solid part", (Shape3DIR(BoxIR(5, 5, 5)),))
    translator = ShapeTranslator()
    translator.validate_sheet_scope(
        ModelIR((ComponentIR("Assembly", (part, copy, other), assembly=True),))
    )
    plan, roots = translator.plan_model(ModelIR(part.objects), owner=part)
    assert roots == (1,)
    assert plan[0].sheet is not None
    assert plan[1].target == 0
    mixed = ComponentIR("Mixed", (sheet, other))
    with pytest.raises(ForgeError, match="one local sheet root"):
        translator.validate_sheet_scope(ModelIR((mixed,)))


def test_component_sheet_rule_collision_preserves_independent_expressions():
    """Given: An existing rule with the same authored name in another owner.
    When: Allocate a physical rule for a separate component.
    Then: Preserve the source expression and avoid editing the existing rule.
    """
    thickness = ParameterIR("thickness_mm", LiteralIR(2))
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", thickness, 2)))
    (step,) = ShapeTranslator().translate(ModelIR((sheet,)))
    assert step.sheet is not None
    rule = step.sheet.rule
    existing = {"rules": [{"rule": {"name": "Rule"}}]}
    allocated = allocate_component_sheet_rule(rule, existing, 7)
    assert allocated.name == "Rule (component 7)"
    assert allocated.thickness == rule.thickness == "thickness_mm"
    assert allocated.expected == rule.expected
    assert rule.name == "Rule"
    validate_new_sheet_rule(allocated, existing)
    assert allocate_component_sheet_rule(rule, {"rules": []}, 7) is rule


def test_component_sheet_creation_checks_owner_even_with_exact_name():
    """Given: A native sheet flange returns the requested physical name.
    When: Validate creation inside an observed component.
    Then: Require an independent check of actual body ownership.
    """
    blank = SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),))
    sheet = Shape3DIR(SheetBaseIR(blank, SheetRuleIR("Rule", 2, 2)), name="Sheet")
    (step,) = ShapeTranslator().translate(ModelIR((sheet,)))
    transition = validate_transition(
        step.command.bind_sketch(17),
        {
            "bodies": ["Sheet"],
            "created_bodies": ["Sheet"],
            "changed_bodies": [],
            "removed_bodies": [],
            "feature": 11,
        },
        target=None,
        tool=None,
        live=set(),
        completed=set(),
        expected_name="Sheet",
        native_owner=7,
    )
    assert transition.owner_check == "Sheet"


def test_standard_sheet_cuts_keep_one_receiver_before_and_after_fold():
    """Given: A sheet with an underside counterbore and later ordinary cuts.
    When: Plan the existing hole, fold, extrusion and cylinder operations.
    Then: Every feature binds to the same native material lineage.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    bore = Shape3DIR(
        HoleIR(
            blank,
            3.2,
            Depth.THROUGH_ALL,
            (-20, 0, 0),
            (0, 0, 1),
            CounterboreIR(4, 0.4),
        )
    )
    folded = Shape3DIR(SheetFoldIR(bore, ((20, -20), (20, 20)), 90, (-30, 0, 0)))
    sketch = SketchIR("Trim", Plane.XY, (Circle2DIR(4, (0, 0)),), offset=2)
    cut = Shape3DIR(BooleanIR(folded, Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    result = Shape3DIR(
        BooleanIR(cut, Shape3DIR(CylinderIR(3, 4), position=(-10, 0, 1)), "cut")
    )
    steps, roots = ShapeTranslator().plan_model(ModelIR((result,)))
    assert roots == (4,)
    assert [step.target for step in steps] == [None, 0, 1, 2, 3]
    assert all(step.tool is None for step in steps)
    assert steps[1].command.bind("Sheet", None).to_dict()["command"] == "solid.hole"
    assert steps[3].command.operation == "cut"
    assert steps[4].command.operation == "cut"
    assert steps[4].command.bind("Sheet", None).to_dict()["params"]["targets"] == [
        "Sheet"
    ]


def test_sheet_direct_sketch_patterns_keep_one_cut_receiver():
    """Given: A flat sheet and two independently patterned circle profiles.
    When: Apply their sketch as one full-depth cut and fold the sheet.
    Then: Plan one native all-profile extrusion on the exact sheet receiver.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 120),)),
            SheetRuleIR("Rule", 2, 2),
        ),
        name="Sheet",
    )
    count = ParameterIR("round_count", LiteralIR(2), "")
    sketch = SketchIR(
        "Independent patterns",
        Plane.XY,
        (Circle2DIR(4, (-20, -40)), Circle2DIR(3, (-10, -35))),
        patterns=tuple(
            RectangularPatternIR(
                LocalSourceIR("entity", index),
                quantity,
                pitch,
                1,
                None,
                (0, 1),
                None,
                "start",
                "start",
                False,
                False,
            )
            for index, quantity, pitch in ((0, count, 20), (1, 3, 25))
        ),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(blank, Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    folded = Shape3DIR(SheetFoldIR(cut, ((20, -60), (20, 60)), 90))
    steps, roots = ShapeTranslator().plan_model(ModelIR((folded,)))
    assert roots == (2,)
    assert [step.target for step in steps] == [None, 0, 1]
    assert all(step.tool is None for step in steps)
    assert steps[1].extrusion.sketch is sketch
    assert steps[1].command.operation == "cut"
    assert steps[1].command.all_profiles
    bound = steps[1].command.bind("Sheet", None).bind_sketch(17, ())
    assert bound.to_dict()["params"]["targets"] == ["Sheet"]
    assert bound.to_dict()["params"]["profiles"] == "all"


def test_component_independent_sheet_and_solid_roots():
    """Given: Two local sheets, one finally placed, and an ordinary solid.
    When: Plan the same functional component without creating child owners.
    Then: Preserve the individual sheet receiver chains and ordinary solid.
    """
    first = Shape3DIR(
        SheetBaseIR(
            SketchIR("Foot", Plane.XY, (Rectangle2DIR(80, 40),)),
            SheetRuleIR("Rule", 2, 2),
        ),
        name="Foot",
    )
    second = Shape3DIR(
        SheetBaseIR(
            SketchIR("Spring", Plane.XY, (Rectangle2DIR(20, 30),)),
            SheetRuleIR("Rule", 3, 3),
        ),
        name="Spring",
    )
    rotated = Shape3DIR(BodyRotateIR(second, (180, 0, 0)), name="Spring")
    placed = Shape3DIR(Move3DIR(rotated, (0, 60, 0)), name="Spring")
    pin = Shape3DIR(CylinderIR(4, 8), name="Pin")
    owner = ComponentIR("Base", (first, placed, pin))
    translator = ShapeTranslator()
    translator.validate_sheet_scope(ModelIR((owner,)))
    plan, roots = translator.plan_model(ModelIR(owner.objects), owner=owner)
    assert roots == (0, 3, 4)
    assert [step.target for step in plan] == [None, None, 1, 2, None]
    assert [step.sheet_receiver for step in plan] == [True, True, True, True, False]
    assert plan[0].sheet is not None and plan[1].sheet is not None
    assert all(step.tool is None for step in plan)
