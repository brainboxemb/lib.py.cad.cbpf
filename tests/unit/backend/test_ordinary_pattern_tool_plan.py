"""Ordinary rectangular pattern tools preserve authored ownership and binding."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.component import ComponentIR, OccurrenceIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import (
    BodyCopyIR,
    BodyMoveIR,
    BodyPatternIR,
    BooleanIR,
    Face,
    ShapeIR,
)
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces


def _intent(operation="join", count=3):
    plate = ShapeIR(BoxIR(60, 40, 5), name="Plate")
    seed = ShapeIR(CylinderIR(4, 8), position=(-20, -5, 4))
    tool = ShapeIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (count, 2),
            (10, 12),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    return ShapeIR(BooleanIR(plate, tool, operation)), tool, seed


@pytest.mark.verifies("VER-SHAPE-PATTERN-TOOL-PLAN", id="TEST-SHAPE-PATTERN-TOOL-PLAN")
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("count", [1, 3])
def test_ordinary_pattern_tool_exact_plan(operation, count):
    """Given: A direct cylinder pattern as the ordinary Boolean operand.
    When: Plan the same authored result and its explicit applied equivalent.
    Then: Bind the same seed feature and retain the original ordinary IR.
    """
    param = ParameterIR("count", LiteralIR(count), "")
    root, tool, seed = _intent(operation, param)
    before = root.to_dict()
    plan = ShapeTranslator().translate_shape(root)
    assert root.to_dict() == before
    assert root.geometry.right is tool
    assert tool.geometry.source is seed
    assert not tool.geometry.has_feature_source
    applied = ShapeIR(BooleanIR(root.geometry.left, seed, operation))
    equivalent = ShapeIR(
        replace(
            tool.geometry,
            source=applied,
            source_step=0 if operation == "cut" else None,
            operation_ref=0 if operation == "join" else None,
        )
    )
    assert plan == ShapeTranslator().translate_shape(equivalent)
    assert len(plan) == 3
    assert isinstance(plan[1].command, CylinderCommand)
    assert plan[1].command.operation == operation
    assert plan[1].pattern_source and plan[1].target == 0
    assert plan[1].tool is None
    assert isinstance(plan[2].command, PatternCommand)
    assert plan[2].command.feature_sources == (1,)
    assert plan[2].target == 1
    assert plan[2].command.params["count1"] == "count"
    assert plan[2].result_role == "single"


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-PLAN", id="TEST-SHAPE-PATTERN-TOOL-TERMINAL"
)
def test_independent_pattern_and_subsequent_cut():
    """Given: The standalone tool or the completed ordinary Boolean.
    When: Plan the independent pattern and a later material cut.
    Then: The standalone set is terminal and the Boolean is one receiver.
    """
    root, tool, _ = _intent()
    independent = ShapeTranslator().translate_shape(tool)
    assert independent[-1].result_role == "terminal_pattern"
    later = ShapeIR(BooleanIR(root, ShapeIR(CylinderIR(2, 20)), "cut"))
    plan = ShapeTranslator().translate_shape(later)
    assert len(plan) == 4
    assert isinstance(plan[-1].command, CylinderCommand)
    assert plan[-1].target == 2


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-SCOPE", id="TEST-SHAPE-PATTERN-TOOL-SHARED"
)
@pytest.mark.parametrize(
    "fault",
    ["tool-root", "seed-root", "tool-reuse", "seed-reuse", "ancestor", "copy", "face"],
)
def test_independent_tool_uses_are_refused(fault):
    """Given: A tool or seed also needed by an independent authored use.
    When: Plan the ordinary Boolean and the other dependency.
    Then: Reject before lowering rather than discard an independent identity.
    """
    root, tool, seed = _intent()
    other_plate = ShapeIR(BoxIR(60, 40, 5), name="Other")
    if fault == "tool-root":
        other = tool
    elif fault == "seed-root":
        other = seed
    elif fault == "tool-reuse":
        other = ShapeIR(BooleanIR(other_plate, tool, "cut"))
    elif fault == "seed-reuse":
        other = ShapeIR(BooleanIR(other_plate, seed, "join"))
    elif fault == "ancestor":
        other = ShapeIR(BodyMoveIR(root, (80, 0, 0)))
    elif fault == "copy":
        other = ShapeIR(BodyCopyIR(seed))
    else:
        sketch = SketchIR("Other", Face(seed, Faces.TOP), (Circle2DIR(2),))
        other = ShapeIR(ExtrudeIR(sketch, 2))
    with pytest.raises(ForgeError, match="exclusive authored use"):
        ShapeTranslator().translate(ModelIR((root, other)))


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-SCOPE", id="TEST-SHAPE-PATTERN-TOOL-OWNERS"
)
def test_pattern_tool_owner_preflight():
    """Given: Distinct definitions, a shared seed and a linked occurrence.
    When: Audit the actual material construction paths before local planning.
    Then: Distinguish shared independent uses from linked occurrences.
    """
    root, _, seed = _intent()
    definition = ComponentIR("First", (root,))
    translator = ShapeTranslator()
    translator.validate_pattern_tool_uses(
        ModelIR((definition, OccurrenceIR(definition)))
    )
    with pytest.raises(ForgeError, match="exclusive authored use"):
        translator.validate_pattern_tool_uses(
            ModelIR((definition, ComponentIR("Second", (seed,))))
        )
    with pytest.raises(ForgeError, match="exclusive authored use"):
        translator.validate_pattern_tool_uses(
            ModelIR((seed, definition, OccurrenceIR(definition)))
        )
    other, _, _ = _intent()
    translator.validate_pattern_tool_uses(
        ModelIR((definition, ComponentIR("Second", (other,))))
    )


@pytest.mark.verifies(
    "VER-SHAPE-PATTERN-TOOL-SCOPE", id="TEST-SHAPE-PATTERN-TOOL-LIMITS"
)
@pytest.mark.parametrize(
    "fault",
    [
        "box",
        "linear",
        "center",
        "reverse",
        "named-seed",
        "named-tool",
        "painted-seed",
        "intersect",
        "moved-tool",
        "symbolic-other-grid",
        "named-cut",
        "selected-cut",
    ],
)
def test_ordinary_pattern_tool_scope(fault):
    """Given: An ordinary pattern outside the bounded cylinder tool contract.
    When: Request a material combination.
    Then: Preserve the refusal instead of selecting a different feature.
    """
    root, tool, seed = _intent("cut")
    pattern = tool.geometry
    if fault == "box":
        pattern = replace(pattern, source=ShapeIR(BoxIR(4, 4, 8)))
    elif fault == "linear":
        pattern = BodyPatternIR(seed, "linear", (3,), (10,), (1, 0, 0))
    elif fault == "center":
        pattern = replace(pattern, alignment=("center", "start"))
    elif fault == "reverse":
        pattern = replace(pattern, reversed=(True, False))
    elif fault == "named-seed":
        pattern = replace(pattern, source=replace(seed, name="Tool"))
    elif fault == "symbolic-other-grid":
        offset = ParameterIR("seed_x_mm", LiteralIR(2), "mm")
        pattern = replace(
            pattern,
            source=ShapeIR(BodyMoveIR(seed, (offset, 0, 0))),
            direction=(0, 1, 0),
            direction2=(1, 0, 0),
        )
    elif fault == "painted-seed":
        pattern = replace(pattern, source=replace(seed, appearance="#112233"))
    tool = replace(tool, geometry=pattern)
    if fault == "named-tool":
        tool = replace(tool, name="Tools")
    if fault == "moved-tool":
        tool = replace(tool, position=(1, 0, 0))
    root = replace(
        root,
        geometry=BooleanIR(
            root.geometry.left, tool, "intersect" if fault == "intersect" else "cut"
        ),
    )
    if fault == "named-cut":
        root = replace(root, feature_name="Pockets")
    if fault == "selected-cut":
        root = ShapeIR(
            BodyPatternIR(root, "linear", (2,), (10,), (1, 0, 0), source_step=0)
        )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(root)
    assert caught.value.phase == "backend_translation"
