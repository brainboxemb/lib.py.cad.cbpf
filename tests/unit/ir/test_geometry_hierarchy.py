"""Verify the neutral geometry and operation class boundaries."""

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Shape2DIR, Shape3DIR, ShapeIR
from cbpf.ir.operations.history import MoveIR, OperationIR, Shape3DOperationIR
from cbpf.ir.operations.profile import Boolean2DIR, Move2DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import LineSegmentIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.primitives2d.profile import Entity2DIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane


def test_geometry_and_operation_contracts_are_distinct() -> None:
    """Given: A planar primitive, explicit operation and solid result.
    When: Inspect the original geometry and producer objects.
    Then: Share the geometry base without classifying every shape as an operation.
    """
    circle = Circle2DIR(10)
    moved = Move2DIR(circle, (2, 3))
    sketch = SketchIR("Section", Plane.XY, (circle,))
    producer = ExtrudeIR(sketch, 5)
    solid = Shape3DIR(producer)
    assert isinstance(circle, Entity2DIR)
    assert isinstance(circle, Shape2DIR)
    assert isinstance(circle, ShapeIR)
    assert isinstance(solid, ShapeIR)
    assert not isinstance(solid, Shape2DIR)
    assert not isinstance(sketch, ShapeIR)
    assert not isinstance(circle, OperationIR)
    assert not isinstance(solid, OperationIR)
    assert isinstance(moved, Shape2DIR) and isinstance(moved, OperationIR)
    assert isinstance(moved, MoveIR)
    assert moved.source is circle
    assert isinstance(producer, Shape3DOperationIR)
    assert isinstance(producer, OperationIR)
    assert solid.producer is producer
    assert solid.operations[0] is producer
    assert producer.operands().by_role("profile")[0] is sketch
    assert moved.operands().by_role("source")[0] is circle
    assert circle.is_profile_expression() and moved.is_profile_expression()
    assert ModelIR((solid,)).objects[0] is solid
    box = Shape3DIR(BoxIR(2, 3, 4))
    assert isinstance(box, ShapeIR)
    assert box.producer.operands().items == ()
    translated = solid.translated(2, 3, 4)
    assert isinstance(translated.producer, MoveIR)
    assert translated.producer.source is solid
    assert translated.producer.offset == (2, 3, 4)
    assert translated.producer.to_dict()["type"] == "move3d"
    assert moved.to_dict()["type"] == "move2d"


def test_open_planar_geometry_is_not_a_material_profile() -> None:
    """Given: An open chain and a closed circle.
    When: Attempt to use the open path as a Boolean or extrusion source.
    Then: Reject material operations without excluding the chain from geometry.
    """
    chain = OpenChainIR(((0, 0), (2, 0)), (LineSegmentIR("edge"),))
    circle = Circle2DIR(10)
    assert isinstance(chain, Shape2DIR)
    assert not isinstance(chain, OperationIR)
    assert not chain.is_profile_expression()
    assert not Move2DIR(chain, (2, 3)).is_profile_expression()
    assert Boolean2DIR("cut", circle, Circle2DIR(4)).is_profile_expression()

    for left, right in ((circle, chain), (chain, circle)):
        with pytest.raises(ForgeError) as caught:
            Boolean2DIR("cut", left, right)
        assert caught.value.code == "INVALID_BOOLEAN"

    with pytest.raises(ForgeError) as caught:
        ExtrudeIR(chain, 5)
    assert caught.value.code == "INVALID_EXTRUDE"


def test_planar_history_contains_original_receiver_operations():
    """Given: A planar receiver, two moves and an independently moved tool.
    When: Inspect the Boolean result and its subsequent move.
    Then: Retain the original receiver operations without including tool history.
    """
    circle = Circle2DIR(20)
    first = Move2DIR(circle, (5, 0))
    second = Move2DIR(first, (0, 3))
    tool = Move2DIR(Circle2DIR(4), (5, 3))
    cut = Boolean2DIR("cut", second, tool)
    result: ShapeIR = Move2DIR(cut, (1, 0))

    assert tuple(circle.operations) == ()
    assert tuple(tool.operations) == (tool,)
    assert len(result.operations) == 4
    for actual, expected in zip(
        result.operations, (first, second, cut, result), strict=True
    ):
        assert actual is expected
    assert cut.operands().by_role("tool")[0] is tool
    assert result.operations.index_of(cut) == 2
    assert tuple(second.operations) == (first, second)
    assert first.source is circle


def test_open_planar_geometry_exposes_its_own_operations():
    """Given: An open path and a moved expression.
    When: Read their histories through the common geometry interface.
    Then: The path remains a primitive and the move retains its original source.
    """
    path = OpenChainIR(((0, 0), (2, 0)), (LineSegmentIR("edge"),))
    moved: ShapeIR = Move2DIR(path, (2, 3))
    assert len(path.operations) == 0
    assert len(moved.operations) == 1
    assert moved.operations[0] is moved


def test_entity_geometry_evaluates_moves_without_replacing_history():
    """Given: A circle with one symbolic move and one literal move.
    When: Calculate the final positioned entity directly in the IR.
    Then: Keep the parameter, original circle and both operation objects.
    """
    offset = ParameterIR("offset_mm", LiteralIR(5), "mm")
    original = Circle2DIR(20)
    first = Move2DIR(original, (offset, 0))
    second = Move2DIR(first, (0, 3))
    before = second.to_dict()

    assert original.entity_geometry() is original
    evaluated = second.entity_geometry()
    assert isinstance(evaluated, Circle2DIR)
    assert evaluated.position[0] is offset
    assert tuple(map(scalar_value, evaluated.position)) == (5, 3)
    assert original.position == (0, 0)
    assert second.to_dict() == before
    assert second.operations[0] is first
    assert second.operations[1] is second
    assert first.source is original


def test_entity_geometry_does_not_infer_unsupported_single_entities():
    """Given: A planar Boolean result and an open path.
    When: Ask for a single positioned closed entity.
    Then: Do not invent a geometry result for the existing unsupported cases.
    """
    result = Boolean2DIR("cut", Circle2DIR(20), Circle2DIR(4))
    path = OpenChainIR(((0, 0), (2, 0)), (LineSegmentIR("edge"),))
    for expression in (result, path):
        assert expression.entity_geometry() is None
        assert Move2DIR(expression, (2, 3)).entity_geometry() is None
