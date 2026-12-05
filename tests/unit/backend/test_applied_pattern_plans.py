"""Exact native feature spans are shared by named and direct pattern selectors."""

import pytest

from forge.backend.solidcraft.commands.combine import CombineCommand
from forge.backend.solidcraft.commands.pattern import PatternCommand
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.primitives3d import BoxIR, CylinderIR
from forge.ir.shape import BodyPatternIR, BooleanIR, ShapeIR
from forge.shared.diagnostics import ForgeError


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
