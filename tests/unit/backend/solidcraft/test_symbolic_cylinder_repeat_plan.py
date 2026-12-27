"""Plan the exact immediate applied repeat of a symbolically moved cylinder."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    moved_cylinder_chain,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.component import ComponentIR, OccurrenceIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import (
    BodyCopyIR,
    BodyPatternIR,
    BooleanIR,
    Face,
    Move3DIR,
    Shape3DIR,
)
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Faces


def _intent(axis=Axis.Z, multiple=False, x=None, count=None):
    plate = Shape3DIR(BoxIR(60, 40, 2), name="Plate", anchor=Anchor.BOTTOM)
    cylinder = Shape3DIR(CylinderIR(8, 4, axis), anchor=Anchor.BOTTOM)
    if x is None:
        x = ParameterIR("x_mm", LiteralIR(-20), "mm")
    inner = Shape3DIR(Move3DIR(cylinder, (x, -1, 2)), position=(0, 1, 0))
    tool = Shape3DIR(Move3DIR(inner, (2, 0, 0))) if multiple else inner
    joined = Shape3DIR(BooleanIR(plate, tool, "join"))
    if count is None:
        count = ParameterIR("nx_count", LiteralIR(1), "")
    root = Shape3DIR(
        BodyPatternIR(
            joined,
            "rectangular",
            (count, 1),
            (20, 12),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    return root, tool, inner, cylinder


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PLAN", id="TEST-SHAPE-SYMBOLIC-CYLINDER-PLAN"
)
@pytest.mark.parametrize("axis", [Axis.Z, -Axis.Z])
@pytest.mark.parametrize("multiple", [False, True])
def test_symbolic_cylinder_repeat_plan(axis, multiple):
    """Given: A relative symbolic cylinder move and singular applied repeat.
    When: Plan the join with its exact selected feature.
    Then: Preserve the authored chain, symbolic coordinate and one receiver.
    """
    root, tool, _, _ = _intent(axis, multiple)
    before = root.to_dict()
    plan = ShapeTranslator().translate_shape(root)
    assert root.to_dict() == before
    assert root.geometry.source.geometry.right is tool
    assert len(plan) == 3
    seed = plan[1]
    assert isinstance(seed.command, CylinderCommand)
    assert seed.command.operation == "join"
    assert seed.command.base == (
        "(2 mm + x_mm)" if multiple else "x_mm",
        0,
        2 if axis == Axis.Z else 6,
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


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PLAN", id="TEST-SHAPE-SYMBOLIC-CYLINDER-SHARED"
)
@pytest.mark.parametrize("member", ["outer", "inner", "cylinder"])
@pytest.mark.parametrize("separate_owner", [False, True])
def test_symbolic_cylinder_repeat_shared_member(member, separate_owner):
    """Given: An independent use of any member of a consumed move chain.
    When: Validate all material paths before lowering.
    Then: Reject the shared member rather than consume its identity.
    """
    root, outer, inner, cylinder = _intent(multiple=True)
    other = {"outer": outer, "inner": inner, "cylinder": cylinder}[member]
    translator = ShapeTranslator()
    objects = (
        (ComponentIR("First", (root,)), ComponentIR("Second", (other,)))
        if separate_owner
        else (root, other)
    )
    with pytest.raises(ForgeError, match="exclusive authored use"):
        translator.validate_pattern_tool_uses(ModelIR(objects))


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PLAN", id="TEST-SHAPE-SYMBOLIC-CYLINDER-COPY"
)
def test_symbolic_cylinder_repeat_copy_and_link():
    """Given: A copied seed or a linked occurrence of the whole definition.
    When: Check independent construction paths.
    Then: Reject the copy but permit the linked occurrence.
    """
    root, _, inner, cylinder = _intent(multiple=True)
    definition = ComponentIR("Owner", (root,))
    translator = ShapeTranslator()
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
    equal_root, _, _, _ = _intent(
        multiple=True, x=inner.geometry.offset[0], count=root.geometry.counts[0]
    )
    assert equal_root is not root and equal_root.to_dict() == root.to_dict()
    translator.validate_pattern_tool_uses(
        ModelIR((definition, ComponentIR("Other", (equal_root,))))
    )


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PLAN", id="TEST-SHAPE-SYMBOLIC-CYLINDER-LIMITS"
)
@pytest.mark.parametrize(
    "fault", ["center", "reverse", "named", "painted-seed", "other-grid", "group"]
)
def test_symbolic_cylinder_repeat_limits(fault):
    """Given: A moved cylinder outside the bounded singular default grid.
    When: Request an applied repeat.
    Then: Reject before execution instead of changing its meaning.
    """
    root, tool, _, _ = _intent()
    pattern = root.geometry
    if fault == "center":
        pattern = replace(pattern, alignment=("center", "start"))
    elif fault == "reverse":
        pattern = replace(pattern, reversed=(True, False))
    elif fault == "named":
        joined = pattern.source
        named = replace(tool, name="Tool")
        joined = replace(joined, geometry=replace(joined.geometry, right=named))
        pattern = replace(pattern, source=joined)
    elif fault == "painted-seed":
        joined = pattern.source
        painted = replace(tool.geometry.source, appearance="#112233")
        moved = replace(tool, geometry=replace(tool.geometry, source=painted))
        joined = replace(joined, geometry=replace(joined.geometry, right=moved))
        pattern = replace(pattern, source=joined)
    elif fault == "other-grid":
        pattern = replace(pattern, direction=(0, 1, 0), direction2=(1, 0, 0))
    else:
        cut = Shape3DIR(BooleanIR(pattern.source, Shape3DIR(CylinderIR(2, 8)), "cut"))
        pattern = replace(pattern, source=cut, operation_refs=(1, 0))
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(replace(root, geometry=pattern))
    assert caught.value.phase == "backend_translation"


@pytest.mark.verifies(
    "VER-SHAPE-SYMBOLIC-CYLINDER-PLAN", id="TEST-SHAPE-SYMBOLIC-CYLINDER-NO-DEMAND"
)
def test_unselected_symbolic_cylinder_retains_ordinary_join():
    """Given: The same symbolic cylinder join without a repeat demand.
    When: Plan the ordinary Boolean.
    Then: Retain the existing independent-tool Combine behavior.
    """
    root, _, _, _ = _intent()
    plan = ShapeTranslator().translate_shape(root.geometry.source)
    assert isinstance(plan[-1].command, CombineCommand)
    assert plan[-1].tool is not None


def test_moved_cylinder_chain_retains_exact_snapshots_and_boundaries():
    """Inspect the original moved cylinder chain before pattern lowering.

    Given: Two relative Moves on one cylinder and an independent body copy.
    When: Resolve the bounded cylinder tool history.
    Then: Return the three exact original snapshots in newest-first order,
          refusing a named intermediate result or a copy boundary.
    """
    _, outer, inner, cylinder = _intent(multiple=True)
    chain = moved_cylinder_chain(outer)
    assert chain is not None
    assert tuple(map(id, chain)) == tuple(map(id, (outer, inner, cylinder)))
    assert moved_cylinder_chain(cylinder) is None
    assert moved_cylinder_chain(replace(outer, name="Tool")) is None
    named_inner = Shape3DIR(Move3DIR(replace(inner, name="Tool"), (2, 0, 0)))
    assert moved_cylinder_chain(named_inner) is None

    copied = Shape3DIR(BodyCopyIR(cylinder))
    moved_copy = Shape3DIR(Move3DIR(copied, (3, 0, 0)))
    assert moved_cylinder_chain(moved_copy) is None
