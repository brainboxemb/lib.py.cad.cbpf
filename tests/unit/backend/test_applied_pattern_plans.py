"""Exact native feature spans are shared by named and direct pattern selectors."""

import pytest

from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, EdgeModifierIR, Face, ShapeIR
from cbpf.ir.sketch import Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces


def test_named_and_direct_pattern_select_same_exact_native_command():
    """Given: A named earlier cut and an unrelated later cut.
    When: Plan the same pattern by name or by the legacy exact source index.
    Then: Bind the same feature-producing command, not the later receiver result.
    """
    base = ShapeIR(BoxIR(60, 40, 8))
    tool = ShapeIR(CylinderIR(5, 20), position=(-10, 0, 0))
    earlier = ShapeIR(BooleanIR(base, tool, "cut"), feature_name="Bore")
    other = ShapeIR(CylinderIR(3, 20), position=(10, 0, 0))
    receiver = ShapeIR(BooleanIR(earlier, other, "cut"))
    direct = ShapeIR(
        BodyPatternIR(receiver, "linear", (2,), (12,), (1, 0, 0), source_step=1)
    )
    named = ShapeIR(
        BodyPatternIR(receiver, "linear", (2,), (12,), (1, 0, 0), feature="Bore")
    )

    direct_plan = ShapeTranslator().translate_shape(direct)
    named_plan = ShapeTranslator().translate_shape(named)
    assert direct_plan == named_plan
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
    When: Plan the named pattern and then try the legacy direct source mode.
    Then: Preserve the named combine feature and the direct-mode rejection.
    """
    base = ShapeIR(BoxIR(60, 40, 8))
    first = ShapeIR(CylinderIR(5, 20), position=(-10, 0, 0))
    second = ShapeIR(CylinderIR(3, 20), position=(-8, 0, 0))
    tool = ShapeIR(BooleanIR(first, second, "join"))
    cut = ShapeIR(BooleanIR(base, tool, "cut"), feature_name="Bore")
    named = ShapeIR(
        BodyPatternIR(cut, "linear", (2,), (12,), (1, 0, 0), feature="Bore")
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

    direct = ShapeIR(
        BodyPatternIR(cut, "linear", (2,), (12,), (1, 0, 0), source_step=0)
    )
    with pytest.raises(ForgeError, match="Patterned composite cuts"):
        ShapeTranslator().translate_shape(direct)


@pytest.mark.parametrize("kind", ["cylinder", "extrude"])
def test_additive_pattern_binds_one_native_join(kind):
    """Given: A direct additive primitive or face-attached extrusion.
    When: Plan a rectangular pattern of the exact applied join.
    Then: Bind one native feature without creating or combining tool bodies.
    """
    base = ShapeIR(BoxIR(60, 40, 8))
    if kind == "cylinder":
        tool = ShapeIR(CylinderIR(5, 6), position=(-10, -5, 6))
    else:
        sketch = SketchIR(
            "Seed", Face(base, Faces.TOP), (Rectangle2DIR(5, 4, (-10, -5)),)
        )
        tool = ShapeIR(ExtrudeIR(sketch, 6))
    applied = ShapeIR(BooleanIR(base, tool, "join"))
    patterned = ShapeIR(
        BodyPatternIR(
            applied,
            "rectangular",
            (2, 2),
            (20, 10),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_ref=0,
        )
    )
    plan = ShapeTranslator().translate_shape(patterned)
    assert len(plan) == 3
    assert plan[1].target == 0
    assert plan[1].tool is None
    assert plan[1].pattern_source
    assert plan[2].target == 1
    command = plan[2].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (1,)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
@pytest.mark.verifies("VER-SOLPAT-MODIFIER-PLAN", id="TEST-SOLPAT-MODIFIER-PLAN")
def test_modifier_pattern_binds_exact_feature(kind):
    """Given: A neutral modifier after a cut pattern on one receiver.
    When: Plan the rectangular repetition of the exact modifier result.
    Then: Bind the modifier, not the preceding cut or its pattern.
    """
    base = ShapeIR(BoxIR(80, 60, 8))
    tool = ShapeIR(CylinderIR(6, 20), position=(-20, -15, 0))
    cut = ShapeIR(BooleanIR(base, tool, "cut"))
    grid = ShapeIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (2, 2),
            (40, 30),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            source_step=0,
        )
    )
    applied = ShapeIR(
        EdgeModifierIR(grid, 0.5, Edges("points", points=((-17, -15, 4),)), kind=kind)
    )
    patterned = ShapeIR(
        BodyPatternIR(
            applied,
            "rectangular",
            (2, 2),
            (40, 30),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_ref=0,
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
def test_group_binds_supported_immediate_join():
    """Given: A direct cut followed by an immediate cylinder join.
    When: Plan a rectangular pattern selecting both exact operations.
    Then: Bind the two target-bound commands in their original order.
    """
    base = ShapeIR(BoxIR(80, 60, 8))
    cutter = ShapeIR(CylinderIR(2, 20), position=(-20, -15, 0))
    cut = ShapeIR(BooleanIR(base, cutter, "cut"))
    tool = ShapeIR(CylinderIR(3, 5), position=(-10, -15, 5))
    joined = ShapeIR(BooleanIR(cut, tool, "join"))
    patterned = ShapeIR(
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
