"""Plan ordinary pattern tools with parameter-dependent cylinder placement."""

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
    Shape3DIR,
)
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Faces


def _intent(operation="join", axis=Axis.Z, multiple=True, x=None, count=None):
    plate = Shape3DIR(BoxIR(60, 40, 5), name="Plate", anchor=Anchor.BOTTOM)
    cylinder = Shape3DIR(CylinderIR(4, 8, axis), anchor=Anchor.BOTTOM)
    if x is None:
        x = ParameterIR("x_mm", LiteralIR(-20), "mm")
    inner = Shape3DIR(BodyMoveIR(cylinder, (x, -1, 3)), position=(0, 1, 0))
    outer = Shape3DIR(BodyMoveIR(inner, (2, 0, 0))) if multiple else inner
    if count is None:
        count = ParameterIR("nx_count", LiteralIR(1), "")
    tool = Shape3DIR(
        BodyPatternIR(
            outer,
            "rectangular",
            (count, 1),
            (20, 12),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    return Shape3DIR(BooleanIR(plate, tool, operation)), tool, outer, inner, cylinder


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-PLAN", id="TEST-SHAPE-SYMBOLIC-PATTERN-PLAN"
)
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
@pytest.mark.parametrize("multiple", [False, True])
def test_symbolic_ordinary_plan(operation, axis, multiple):
    """Given: A moved cylinder pattern used as an ordinary material operand.
    When: Plan the join or cut, retaining the actual authored nodes.
    Then: Bind the direct cylinder and repeat with symbolic coordinates.
    """
    root, tool, outer, _, _ = _intent(operation, axis, multiple)
    before = root.to_dict()
    plan = ShapeTranslator().translate_shape(root)
    assert root.to_dict() == before
    assert root.geometry.right is tool
    assert tool.geometry.source is outer
    assert not tool.geometry.has_feature_source
    assert len(plan) == 3
    seed = plan[1]
    assert isinstance(seed.command, CylinderCommand)
    assert seed.command.operation == operation
    assert seed.command.base == (
        "(2 mm + x_mm)" if multiple else "x_mm",
        0,
        3 if axis == Axis.Z else 11,
    )
    assert seed.command.axis == (
        axis.value if isinstance(axis, Axis) else axis.unit_vector()
    )
    assert seed.target == 0 and seed.tool is None and seed.pattern_source
    repeat = plan[2]
    assert isinstance(repeat.command, PatternCommand)
    assert repeat.command.feature_sources == (1,)
    assert repeat.command.params["count1"] == "nx_count"
    assert repeat.target == 1 and repeat.result_role == "single"
    if operation == "join":
        applied = Shape3DIR(BooleanIR(root.geometry.left, outer, operation))
        explicit = Shape3DIR(
            replace(tool.geometry, source=applied, operation_refs=(0,))
        )
        assert plan == ShapeTranslator().translate_shape(explicit)


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-PLAN", id="TEST-SHAPE-SYMBOLIC-PATTERN-OWNERS"
)
@pytest.mark.parametrize("member", ["pattern", "outer", "inner", "cylinder"])
@pytest.mark.parametrize("separate_owner", [False, True])
def test_symbolic_pattern_shared_member(member, separate_owner):
    """Given: A pattern tool also used independently at any chain node.
    When: Audit the complete authored material paths.
    Then: Reject that shared identity before CAD execution.
    """
    root, tool, outer, inner, cylinder = _intent()
    other = {"pattern": tool, "outer": outer, "inner": inner, "cylinder": cylinder}[
        member
    ]
    objects = (
        (ComponentIR("First", (root,)), ComponentIR("Second", (other,)))
        if separate_owner
        else (root, other)
    )
    with pytest.raises(ForgeError, match="exclusive authored use"):
        ShapeTranslator().validate_pattern_tool_uses(ModelIR(objects))


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-PLAN", id="TEST-SHAPE-SYMBOLIC-PATTERN-REFERENCES"
)
def test_symbolic_pattern_references_and_independent_control():
    """Given: Exact independent references, or a linked component occurrence.
    When: Audit ownership and plan the independent and completed geometry.
    Then: Refuse shared tools, preserve independent and linked intent.
    """
    root, tool, _, inner, cylinder = _intent()
    translator = ShapeTranslator()
    definition = ComponentIR("Owner", (root,))
    translator.validate_pattern_tool_uses(
        ModelIR((definition, OccurrenceIR(definition)))
    )
    copy = Shape3DIR(BodyCopyIR(cylinder))
    with pytest.raises(ForgeError, match="exclusive authored use"):
        translator.validate_pattern_tool_uses(ModelIR((root, copy)))
    sketch = SketchIR("Other", Face(cylinder, Faces.TOP), (Circle2DIR(2),))
    extrude = Shape3DIR(ExtrudeIR(sketch, 2))
    with pytest.raises(ForgeError, match="exclusive authored use"):
        translator.validate_pattern_tool_uses(ModelIR((root, extrude)))
    equal_root, *_ = _intent(x=inner.geometry.offset[0], count=tool.geometry.counts[0])
    assert equal_root is not root and equal_root.to_dict() == root.to_dict()
    translator.validate_pattern_tool_uses(
        ModelIR((definition, ComponentIR("Other", (equal_root,))))
    )
    assert translator.translate_shape(tool)[-1].result_role == "terminal_pattern"
    later = Shape3DIR(BooleanIR(root, Shape3DIR(CylinderIR(2, 20)), "cut"))
    assert translator.translate_shape(later)[-1].target == 2


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-PATTERN-PLAN", id="TEST-SHAPE-SYMBOLIC-PATTERN-LIMITS"
)
@pytest.mark.parametrize(
    "fault",
    [
        "center",
        "reverse",
        "other-grid",
        "painted-inner",
        "named-cylinder",
        "shifted-pattern",
        "intersect",
        "selected-cut",
    ],
)
def test_symbolic_pattern_scope(fault):
    """Given: A moved cylinder outside the bounded ordinary grid contract.
    When: Request material combination or single-feature selection.
    Then: Reject before execution instead of changing its meaning.
    """
    root, tool, outer, inner, cylinder = _intent("cut")
    pattern = tool.geometry
    if fault == "center":
        pattern = replace(pattern, alignment=("center", "start"))
    elif fault == "reverse":
        pattern = replace(pattern, reversed=(True, False))
    elif fault == "other-grid":
        pattern = replace(pattern, direction=(0, 1, 0), direction2=(1, 0, 0))
    elif fault in {"painted-inner", "named-cylinder"}:
        if fault == "painted-inner":
            inner = replace(inner, appearance="#112233")
        else:
            inner = replace(
                inner,
                geometry=replace(inner.geometry, source=replace(cylinder, name="Tool")),
            )
        pattern = replace(
            pattern,
            source=replace(outer, geometry=replace(outer.geometry, source=inner)),
        )
    tool = replace(tool, geometry=pattern)
    if fault == "shifted-pattern":
        tool = replace(tool, position=(1, 0, 0))
    root = replace(
        root,
        geometry=BooleanIR(
            root.geometry.left, tool, "intersect" if fault == "intersect" else "cut"
        ),
    )
    if fault == "selected-cut":
        root = Shape3DIR(
            BodyPatternIR(root, "linear", (2,), (10,), (1, 0, 0), operation_refs=(0,))
        )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(root)
    assert caught.value.phase == "backend_translation"
