"""Exact native feature spans are shared by named and direct pattern selectors."""

from unittest.mock import Mock

import pytest

from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.mirror import FeatureMirrorCommand
from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.plan import (
    PlanContext,
    PlannedCommand,
    has_applied_feature_targets,
    resolve_feature_spans,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator, _CopyPlan
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import (
    BodyPatternIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    Move3DIR,
    Shape3DIR,
)
from cbpf.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from cbpf.ir.sketch import (
    Circle2DIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    Rectangle2DIR,
    SketchIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces, Plane


def test_named_pattern_binds_the_exact_earlier_command():
    """Given: A named earlier cut and an unrelated later cut.
    When: Plan the pattern using the exact earlier operation reference.
    Then: Bind the same feature-producing command, not the later receiver result.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    tool = Shape3DIR(CylinderIR(5, 20), position=(-10, 0, 0))
    earlier = Shape3DIR(BooleanIR(base, tool, "cut"), feature_name="Bore")
    other = Shape3DIR(CylinderIR(3, 20), position=(10, 0, 0))
    receiver = Shape3DIR(BooleanIR(earlier, other, "cut"))
    direct = Shape3DIR(
        BodyPatternIR(receiver, "linear", (2,), (12,), (1, 0, 0), operation_refs=(1,))
    )
    direct_plan = ShapeTranslator().translate_shape(direct)
    assert len(direct_plan) == 4
    assert direct_plan[1].pattern_source
    assert direct_plan[1].feature_target is earlier
    assert not direct_plan[2].pattern_source
    command = direct_plan[-1].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (1,)
    assert direct_plan[-1].target == 2


def test_named_composite_cut_retains_existing_native_combine_plan():
    """Given: An explicitly named cut using a union of primitive tools.
    When: Plan the named cut and an unnamed composed cut using exact offsets.
    Then: Preserve the named combine and refuse a linear multi-command cut span.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    first = Shape3DIR(CylinderIR(5, 20), position=(-10, 0, 0))
    second = Shape3DIR(CylinderIR(3, 20), position=(-8, 0, 0))
    tool = Shape3DIR(BooleanIR(first, second, "join"))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"), feature_name="Bore")
    named = Shape3DIR(
        BodyPatternIR(cut, "linear", (2,), (12,), (1, 0, 0), operation_refs=(0,))
    )

    plan = ShapeTranslator().translate_shape(named)
    command = plan[-1].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (len(plan) - 2,)
    selected = plan[-2]
    assert isinstance(selected.command, CombineCommand)
    assert selected.command.operation == "cut"
    assert selected.pattern_source
    assert selected.feature_target is cut

    unnamed = Shape3DIR(BooleanIR(base, tool, "cut"))
    direct = Shape3DIR(
        BodyPatternIR(unnamed, "linear", (2,), (12,), (1, 0, 0), operation_refs=(0,))
    )
    with pytest.raises(ForgeError, match="Composed cut patterns require"):
        ShapeTranslator().translate_shape(direct)


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-SCOPE", id="TEST-SOLPAT-ADDITIVE-PLAN")
@pytest.mark.parametrize("mode", ["linear", "rectangular", "circular", "path"])
@pytest.mark.parametrize("kind", ["cylinder", "box", "extrude", "detached", "loft"])
def test_additive_pattern_binds_one_native_join(kind, mode):
    """Given: A direct additive primitive or finite sketch extrusion.
    When: Plan a pattern of the exact applied join.
    Then: Bind one feature without creating or combining tool bodies.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    if kind == "cylinder":
        tool = Shape3DIR(CylinderIR(5, 6), position=(-10, -5, 6))
    elif kind == "box":
        tool = Shape3DIR(BoxIR(5, 4, 6), position=(-10, -5, 6))
    elif kind == "loft":
        sections = (
            SketchIR("Foot", Plane.XY, (Rectangle2DIR(5, 4, (-10, -5)),), offset=3),
            SketchIR("Tip", Plane.XY, (Rectangle2DIR(4, 3, (-10, -5)),), offset=9),
        )
        tool = Shape3DIR(LoftIR(sections))
    else:
        if kind == "extrude":
            sketch = SketchIR(
                "Seed", Face(base, Faces.TOP), (Rectangle2DIR(5, 4, (-10, -5)),)
            )
        else:
            points = ((-10, 2), (-5, 2), (-4, 7), (-11, 7))
            sketch = SketchIR(
                "Seed",
                Plane.YZ,
                (
                    PathIR(
                        tuple(PathVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                        tuple(LineSegmentIR(f"s{i}") for i in range(4)),
                    ),
                ),
                offset=-20,
            )
        tool = Shape3DIR(ExtrudeIR(sketch, 6))
    applied = Shape3DIR(BooleanIR(base, tool, "join"))
    args = {"operation_refs": (0,)}
    counts = (2,)
    spacing = (20,)
    direction = (1, 0, 0)
    if mode == "rectangular":
        counts = (2, 2)
        spacing = (20, 10)
        args.update(
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    elif mode == "circular":
        direction = (0, 0, 1)
        spacing = ()
    elif mode == "path":
        points = ((0, 0), (20, 0), (20, 30), (0, 30))
        args["path"] = SketchIR(
            "Guide",
            Plane.XY,
            (
                PathIR(
                    tuple(PathVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                    tuple(LineSegmentIR(f"s{i}") for i in range(4)),
                ),
            ),
        )
    patterned = Shape3DIR(
        BodyPatternIR(applied, mode, counts, spacing, direction, **args)
    )
    plan = ShapeTranslator().translate_shape(patterned)
    assert len(plan) == 3
    assert plan[1].target == 0
    assert plan[1].tool is None
    assert plan[1].pattern_source
    assert plan[1].command.operation == "join"
    assert not any(isinstance(step.command, CombineCommand) for step in plan)
    if kind == "detached":
        assert plan[1].extrusion.sketch is sketch
    assert plan[2].target == 1
    command = plan[2].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (1,)


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-SCOPE", id="TEST-SOLPAT-ADDITIVE-DEMAND")
def test_selected_join_demand_is_shared_by_pattern_and_mirror():
    """Given: A detached sketch join selected by a pattern or mirror.
    When: Collect the exact applied-operation demand.
    Then: Pattern and mirror share the same exact receiver-bound demand.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    sketch = SketchIR("Seed", Plane.XY, (Rectangle2DIR(5, 4),), offset=3)
    tool = Shape3DIR(ExtrudeIR(sketch, 6))
    applied = Shape3DIR(BooleanIR(base, tool, "join"))
    ordinary = ShapeTranslator().translate_shape(applied)
    assert isinstance(ordinary[-1].command, CombineCommand)
    mirror = Shape3DIR(FeatureMirrorIR(applied, Plane.YZ, (0,)))
    mirror_plan = _CopyPlan()
    mirror_plan.collect(mirror)
    assert id(applied) in mirror_plan.pattern_sources
    mirror_steps = ShapeTranslator().translate_shape(mirror)
    assert mirror_steps[1].target == 0 and mirror_steps[1].tool is None
    assert mirror_steps[-1].command.feature_sources == (1,)
    row = Shape3DIR(
        BodyPatternIR(applied, "linear", (3,), (15,), (1, 0, 0), operation_refs=(0,))
    )
    row_plan = _CopyPlan()
    row_plan.collect(row)
    assert id(applied) in row_plan.pattern_sources
    row_steps = ShapeTranslator().translate_shape(row)
    assert row_steps[1].target == 0 and row_steps[1].tool is None
    assert row_steps[-1].command.feature_sources == (1,)


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-SCOPE", id="TEST-SOLPAT-CONSUMING-JOIN")
def test_separate_tool_pattern_binds_consuming_join():
    """Given: A named detached extrusion that remains a separate tool.
    When: Plan an immediate default linear row.
    Then: Select the consuming join, not the independent tool extrusion.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    sketch = SketchIR("Seed", Plane.XY, (Rectangle2DIR(5, 4),), offset=3)
    tool = Shape3DIR(ExtrudeIR(sketch, 6), name="Tool")
    applied = Shape3DIR(BooleanIR(base, tool, "join"))
    row = Shape3DIR(
        BodyPatternIR(applied, "linear", (3,), (15,), (1, 0, 0), operation_refs=(0,))
    )
    plan = ShapeTranslator().translate_shape(row)
    assert len(plan) == 4
    assert isinstance(plan[2].command, CombineCommand)
    assert plan[2].command.operation == "join"
    assert plan[2].target == 0 and plan[2].tool == 1
    assert plan[2].pattern_source
    assert not plan[1].pattern_source
    assert plan[3].target == 2
    assert plan[3].command.feature_sources == (2,)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
@pytest.mark.verifies("VER-SOLPAT-MODIFIER-PLAN", id="TEST-SOLPAT-MODIFIER-PLAN")
def test_modifier_pattern_binds_exact_feature(kind):
    """Given: A neutral modifier after a cut pattern on one receiver.
    When: Plan the rectangular repetition of the exact modifier result.
    Then: Bind the modifier, not the preceding cut or its pattern.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    tool = Shape3DIR(CylinderIR(6, 20), position=(-20, -15, 0))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    grid = Shape3DIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (2, 2),
            (40, 30),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    applied = Shape3DIR(
        EdgeModifierIR(grid, 0.5, Edges("points", points=((-17, -15, 4),)), kind=kind)
    )
    patterned = Shape3DIR(
        BodyPatternIR(
            applied,
            "rectangular",
            (2, 2),
            (40, 30),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    plan = ShapeTranslator().translate_shape(patterned)
    assert len(plan) == 5
    assert isinstance(plan[3].command, EdgeModifierCommand)
    assert plan[3].target == 2 and plan[3].tool is None
    assert plan[3].pattern_source
    command = plan[4].command
    assert isinstance(command, PatternCommand)
    assert plan[4].target == 3
    assert command.feature_sources == (3,)


@pytest.mark.verifies("VER-SOLPAT-GROUP-SCOPE", id="TEST-SOLPAT-GROUP-ADDITIVE-PLAN")
@pytest.mark.parametrize("kind", ["cylinder", "box"])
def test_group_binds_supported_immediate_join(kind):
    """Given: A direct cut followed by an immediate receiver-bound join.
    When: Plan a rectangular pattern selecting both exact operations.
    Then: Bind the two target-bound commands in their original order.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    cutter = Shape3DIR(CylinderIR(2, 20), position=(-20, -15, 0))
    cut = Shape3DIR(BooleanIR(base, cutter, "cut"))
    tool = Shape3DIR(
        CylinderIR(3, 5) if kind == "cylinder" else BoxIR(3, 3, 5),
        position=(-10, -15, 5),
    )
    joined = Shape3DIR(BooleanIR(cut, tool, "join"))
    patterned = Shape3DIR(
        BodyPatternIR(
            joined,
            "rectangular",
            (2, 2),
            (30, 30),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0, 1),
        )
    )
    plan = ShapeTranslator().translate_shape(patterned)
    assert len(plan) == 4
    for index, operation in ((1, "cut"), (2, "join")):
        step = plan[index]
        assert step.target == index - 1
        assert step.tool is None
        assert step.pattern_source
        assert (
            step.command.bind("Plate", None).to_dict()["params"]["operation"]
            == operation
        )
    command = plan[-1].command
    assert isinstance(command, PatternCommand)
    assert plan[-1].target == 2
    assert command.feature_sources == (1, 2)


@pytest.mark.parametrize(
    "kind,count,alignment,reverse,angle,indices,slots",
    [
        ("linear", 5, "center", False, 360, (0,), [5]),
        ("linear", 4, "center", True, 360, (0,), [4]),
        ("linear", 4, "end", True, 360, (1, 3), [2, 4]),
        ("circular", 4, "start", False, 360, (2,), [3]),
        ("circular", 4, "start", False, -360, (0,), [4]),
        ("circular", 5, "center", False, 120, (1,), [3]),
        ("circular", 5, "center", True, 120, (0, 1), [2, 4]),
        ("circular", 4, "center", True, -120, (0, 3), [3, 4]),
        ("path", 4, "start", False, 360, (2,), [3]),
        ("rectangular", 4, "center", True, 360, ((0, 0), (1, 2)), [4, 12]),
    ],
)
@pytest.mark.verifies("VER-SOLPAT-OMISSION-PLAN", id="TEST-SOLPAT-OMISSION-PLAN")
def test_pattern_omission_command_numbers(
    kind, count, alignment, reverse, angle, indices, slots
):
    """Given: Initial omission indices with independently known copy numbers.
    When: Translate a neutral feature pattern to its SolidCraft command.
    Then: Preserve symbolic quantities and exclude only the requested copies.
    """
    base = Shape3DIR(BoxIR(100, 100, 8))
    tool = Shape3DIR(CylinderIR(2, 20), position=(0, 0, 0))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    quantity = ParameterIR("copies_count", LiteralIR(count), "")
    extent = ParameterIR("extent_deg", LiteralIR(angle), "deg")
    args = {
        "alignment": (alignment,),
        "reversed": (reverse,),
        "operation_refs": (0,),
        "suppress": indices,
    }
    counts = (quantity,)
    spacing = () if kind == "circular" else (20,)
    if kind == "circular":
        args["angle"] = extent
    elif kind == "path":
        points = ((0, 0), (20, 0), (20, 30), (0, 30))
        args["path"] = SketchIR(
            "Guide",
            Plane.XY,
            (
                PathIR(
                    tuple(PathVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                    tuple(LineSegmentIR(f"s{i}") for i in range(4)),
                ),
            ),
        )
    elif kind == "rectangular":
        counts = (quantity, 3)
        spacing = (20, 10)
        args.update(
            alignment=(alignment, "end"),
            reversed=(reverse, False),
            direction2=(0, 1, 0),
        )
    pattern = BodyPatternIR(cut, kind, counts, spacing, (1, 0, 0), **args)
    plan = ShapeTranslator().translate_shape(Shape3DIR(pattern))
    command = plan[-1].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (1,)
    assert command.params["skip"] == slots
    assert 1 not in slots
    key = "count" if kind in ("circular", "path") else "count1"
    assert command.params[key] == "copies_count"
    if kind == "circular":
        assert command.params["angle"] == "extent_deg"


@pytest.mark.verifies("VER-SOLPAT-SHEET-OMISSION", id="TEST-SOLPAT-SHEET-OMISSION")
def test_sheet_feature_pattern_rejects_omission_before_execution():
    """Given: A flat sheet and a supported applied sketch extrusion cut.
    When: Plan the same rectangular cut pattern with and without omission.
    Then: Preserve the supported sheet pattern and reject sheet omission.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, 120),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    sketch = SketchIR(
        "Opening",
        Plane.XY,
        (Circle2DIR(4, (-15, -40)), Circle2DIR(4, (-15, -30))),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(blank, Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    for indices in ((), ((0, 1),)):
        pattern = Shape3DIR(
            BodyPatternIR(
                cut,
                "rectangular",
                (1, 3),
                (10, 30),
                (1, 0, 0),
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
                operation_refs=(0,),
                suppress=indices,
            )
        )
        if indices:
            with pytest.raises(ForgeError, match="one standalone sheet root"):
                ShapeTranslator().translate_shape(pattern)
        else:
            plan = ShapeTranslator().translate_shape(pattern)
            assert isinstance(plan[-1].command, PatternCommand)
            assert plan[-1].sheet_receiver
            assert "skip" not in plan[-1].command.params


@pytest.mark.parametrize("prior", ["pattern", "mirror"])
@pytest.mark.parametrize("later", ["pattern", "mirror"])
@pytest.mark.verifies("VER-SOLPAT-RECURSIVE-PLAN", id="TEST-SOLPAT-RECURSIVE-PLAN")
def test_recursive_repeat_plan_binds_prior_command(prior, later):
    """Given: A direct cut followed by a same-body repeat.
    When: Repeat the generated features with another operation.
    Then: Bind only the prior repeat command on the exact receiver.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    tool = Shape3DIR(CylinderIR(6, 20), position=(-20, -15, 0))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    previous = Shape3DIR(
        BodyPatternIR(cut, "linear", (2,), (10,), (1, 0, 0), operation_refs=(0,))
        if prior == "pattern"
        else FeatureMirrorIR(cut, Plane.YZ, (0,))
    )
    root = Shape3DIR(
        BodyPatternIR(previous, "linear", (2,), (30,), (0, 1, 0), operation_refs=(0,))
        if later == "pattern"
        else FeatureMirrorIR(previous, Plane.XZ, (0,))
    )
    plan = ShapeTranslator().translate_shape(root)
    assert len(plan) == 4
    assert plan[1].pattern_source
    assert plan[2].pattern_source
    assert isinstance(plan[2].command, (PatternCommand, FeatureMirrorCommand))
    assert isinstance(plan[3].command, (PatternCommand, FeatureMirrorCommand))
    assert plan[2].command.feature_sources == (1,)
    assert plan[3].command.feature_sources == (2,)
    assert plan[3].target == 2
    assert all(step.tool is None for step in plan)


def test_recursive_full_group_plan_retains_explicit_seed_and_repeats():
    """Given: A cut, chamfer, pattern and feature mirror.
    When: Mirror the complete group.
    Then: Bind the four exact preceding feature-producing commands.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    cut = Shape3DIR(
        BooleanIR(base, Shape3DIR(CylinderIR(6, 20), position=(-20, -15, 0)), "cut")
    )
    bevel = Shape3DIR(
        EdgeModifierIR(
            cut, 0.5, Edges("points", points=((-17, -15, 4),)), kind="chamfer"
        )
    )
    pair = Shape3DIR(
        BodyPatternIR(bevel, "linear", (2,), (10,), (1, 0, 0), operation_refs=(1, 0))
    )
    upper = Shape3DIR(FeatureMirrorIR(pair, Plane.YZ, (2, 1, 0)))
    root = Shape3DIR(FeatureMirrorIR(upper, Plane.XZ, (3, 2, 1, 0)))
    plan = ShapeTranslator().translate_shape(root)
    assert len(plan) == 6
    assert all(step.pattern_source for step in plan[1:5])
    assert plan[3].command.feature_sources == (1, 2)
    assert plan[4].command.feature_sources == (1, 2, 3)
    assert plan[5].command.feature_sources == (1, 2, 3, 4)
    assert tuple(step.target for step in plan[1:]) == (0, 1, 2, 3, 4)


@pytest.mark.parametrize(
    "count,omit,expected", [(1, (), True), (2, (1,), True), (2, (), False)]
)
def test_empty_repeat_mirror_effect_is_derived_from_exact_selection(
    count, omit, expected
):
    """Given: A pattern with authored count and omission, then a feature mirror.
    When: Select copies only or also select the original cut.
    Then: Expect an unchanged receiver only when every selected source is empty.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    tool = Shape3DIR(CylinderIR(6, 20), position=(-20, -15, 0))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    prior = Shape3DIR(
        BodyPatternIR(
            cut,
            "linear",
            (count,),
            (10,),
            (1, 0, 0),
            operation_refs=(0,),
            suppress=omit,
        )
    )
    copies = Shape3DIR(FeatureMirrorIR(prior, Plane.YZ, (0,)))
    all_members = Shape3DIR(FeatureMirrorIR(prior, Plane.YZ, (1, 0)))
    command = ShapeTranslator().translate_shape(copies)[-1].command
    complete = ShapeTranslator().translate_shape(all_members)[-1].command
    assert isinstance(command, FeatureMirrorCommand)
    assert isinstance(complete, FeatureMirrorCommand)
    assert command.empty_source is expected
    assert not complete.empty_source


@pytest.mark.parametrize(
    "kind, pitches, align, reverse, indices, slots",
    [
        ("linear", (-12,), ("start",), (False,), (0,), [4]),
        ("linear", (-12,), ("center",), (True,), (0,), [3]),
        (
            "rectangular",
            (-12, 8),
            ("start", "start"),
            (False, False),
            ((0, 1),),
            [8],
        ),
        (
            "rectangular",
            (12, -8),
            ("start", "start"),
            (False, True),
            ((3, 1),),
            [8],
        ),
    ],
)
@pytest.mark.parametrize("symbolic", [False, True])
def test_signed_pattern_omission_preserves_authored_wire(
    kind, pitches, align, reverse, indices, slots, symbolic
):
    """Given: Initial physical omissions and independently known logical slots.
    When: Translate signed pitches with authored alignment and reversal.
    Then: Preserve the signed values, reversal flags and exact omitted slots.
    """
    base = Shape3DIR(BoxIR(120, 100, 8))
    tool = Shape3DIR(CylinderIR(2, 20))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    distances = tuple(
        ParameterIR(f"pitch{i}_mm", LiteralIR(p), "mm") if symbolic else p
        for i, p in enumerate(pitches)
    )
    grid = kind == "rectangular"
    pattern = BodyPatternIR(
        cut,
        kind,
        (4, 2) if grid else (4,),
        distances,
        (1, 0, 0),
        (0, 1, 0) if grid else None,
        alignment=align,
        reversed=reverse,
        operation_refs=(0,),
        suppress=indices,
    )
    command = ShapeTranslator().translate_shape(Shape3DIR(pattern))[-1].command
    assert command.params["skip"] == slots
    assert command.params["reversed"] is reverse[0]
    assert command.params["spacing1"] == ("pitch0_mm" if symbolic else pitches[0])
    if grid:
        assert command.params["reversed2"] is reverse[1]
        assert command.params["spacing2"] == ("pitch1_mm" if symbolic else pitches[1])


@pytest.mark.parametrize(
    "target, tool, consuming_index, expected",
    [
        (0, None, None, True),
        (None, None, None, False),
        (0, 2, None, False),
        (0, 2, 1, True),
        (0, 2, 3, False),
        (None, 2, 1, False),
    ],
)
def test_applied_span_requires_exact_bound_target(
    target, tool, consuming_index, expected
):
    """Given: A resolved span and a separately validated consuming index.
    When: Check target and tool binding for the selected feature commands.
    Then: Require an existing target; allow only the exact consuming tool.
    """
    context = Mock(spec=PlanContext)
    steps = {
        1: PlannedCommand(CombineCommand("cut"), target, tool),
        3: PlannedCommand(MoveCommand((2, 0, 0), None), 1),
    }
    context.step.side_effect = steps.__getitem__
    assert (
        has_applied_feature_targets(
            context,
            (1, 3),
            consuming_indices=() if consuming_index is None else (consuming_index,),
        )
        is expected
    )


@pytest.mark.parametrize("named", [False, True])
@pytest.mark.parametrize(
    "spans, accepted",
    [
        (((1,), (2,)), True),
        (((), (2,)), False),
        (((3,), (2,)), False),
        (((2,), (2,)), False),
    ],
)
def test_feature_span_identity_is_independent_of_label(named, spans, accepted):
    """Given: Two applied cuts and their planned receiver ancestry.
    When: Resolve complete, missing, unrelated or overlapping feature spans.
    Then: Admit only the exact nonoverlapping spans regardless of feature labels.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    first = Shape3DIR(
        BooleanIR(base, Shape3DIR(CylinderIR(5, 20)), "cut"),
        feature_name="Bore" if named else None,
    )
    second = Shape3DIR(BooleanIR(first, Shape3DIR(CylinderIR(3, 20)), "cut"))
    plan = ShapeTranslator().translate_shape(second)
    context = Mock(spec=PlanContext)
    context.step.side_effect = plan.__getitem__
    by_identity = {id(first): spans[0], id(second): spans[1]}
    context.feature_indices.side_effect = lambda node: by_identity[id(node)]
    if accepted:
        assert resolve_feature_spans(context, 2, (first, second)) == (spans, (1, 2))
    else:
        with pytest.raises(
            ForgeError, match="Missing exact applied operation"
        ) as error:
            resolve_feature_spans(context, 2, (first, second))
        assert error.value.code == "INVALID_BODY_COPY"
        assert error.value.phase == "backend_translation"


@pytest.mark.parametrize("group", [False, True])
def test_literal_moved_cylinder_keeps_applied_pattern_span(group):
    """Given: A literal translated cylinder used in a rectangular join repeat.
    When: Select that join alone or together with an earlier cut.
    Then: Preserve the direct feature span even on a non-default grid.
    """
    base = Shape3DIR(BoxIR(80, 60, 8))
    if group:
        cutter = Shape3DIR(CylinderIR(2, 20), position=(-20, -15, 0))
        base = Shape3DIR(BooleanIR(base, cutter, "cut"))
    seed = Shape3DIR(CylinderIR(3, 5))
    tool = Shape3DIR(Move3DIR(seed, (-10, -15, 5)))
    joined = Shape3DIR(BooleanIR(base, tool, "join"))
    patterned = Shape3DIR(
        BodyPatternIR(
            joined,
            "rectangular",
            (2, 2),
            (30, 30),
            (0, 1, 0),
            direction2=(1, 0, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0, 1) if group else (0,),
        )
    )
    plan = ShapeTranslator().translate_shape(patterned)
    assert len(plan) == (4 if group else 3)
    assert plan[-2].tool is None
    assert plan[-2].pattern_source
    assert plan[-1].command.feature_sources == ((1, 2) if group else (1,))
    assert joined.geometry.right is tool
    assert tool.geometry.source is seed


@pytest.mark.parametrize(
    "refs, plane, accepted",
    [
        ((2, 1, 0), Plane.YZ, True),
        ((2, 0), Plane.YZ, False),
        ((2, 1, 0), Plane.XZ, False),
    ],
)
def test_complete_offset_join_cut_mirror_plan(refs, plane, accepted):
    """Given: Two applied offset extrusions and a subsequent through cut.
    When: Mirror the complete chain, omit a member or change the mirror plane.
    Then: Admit only the measured consecutive operation group.
    """
    base = Shape3DIR(BoxIR(60, 30, 8), name="Plate")
    first = Shape3DIR(
        ExtrudeIR(
            SketchIR("First", Plane.XY, (Rectangle2DIR(8, 10, (10, 0)),)),
            8,
            start_offset=2,
        )
    )
    raised = Shape3DIR(BooleanIR(base, first, "join"))
    second = Shape3DIR(
        ExtrudeIR(
            SketchIR("Second", Plane.XY, (Rectangle2DIR(8, 10, (10, 0)),)),
            7,
            start_offset=9,
        )
    )
    extended = Shape3DIR(BooleanIR(raised, second, "join"))
    tool = Shape3DIR(
        ExtrudeIR(
            SketchIR("Bore", Plane.XY, (Circle2DIR(4, (10, 0)),)),
            22,
            start_offset=-5,
        )
    )
    cut = Shape3DIR(BooleanIR(extended, tool, "cut"))
    root = Shape3DIR(FeatureMirrorIR(cut, plane, refs))
    if not accepted:
        with pytest.raises(ForgeError, match="Feature mirror requires"):
            ShapeTranslator().translate_shape(root)
        return
    plan = ShapeTranslator().translate_shape(root)
    indices = tuple(
        i for i, step in enumerate(plan) if isinstance(step.command, CombineCommand)
    )
    assert len(indices) == 3
    assert tuple(plan[i].command.operation for i in indices) == (
        "join",
        "join",
        "cut",
    )
    assert all(plan[i].tool is not None and plan[i].pattern_source for i in indices)
    assert tuple(plan[i].target for i in indices[1:]) == indices[:-1]
    assert isinstance(plan[-1].command, FeatureMirrorCommand)
    assert plan[-1].command.feature_sources == indices
    assert plan[-1].target == indices[-1]
