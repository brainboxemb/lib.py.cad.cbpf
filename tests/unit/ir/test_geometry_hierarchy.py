"""Verify the neutral geometry and operation class boundaries."""

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Shape2DIR, Shape3DIR, ShapeIR
from cbpf.ir.operations.history import MoveIR, OperationIR, Shape3DOperationIR
from cbpf.ir.operations.profile import Boolean2DIR, Move2DIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import LineSegmentIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.primitives2d.profile import Entity2DIR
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
