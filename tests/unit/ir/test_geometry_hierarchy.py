"""Verify the neutral geometry and operation class boundaries."""

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Shape2DIR, Shape3DIR, ShapeIR
from cbpf.ir.operations.history import MoveIR, OperationIR, Shape3DOperationIR
from cbpf.ir.operations.profile import Boolean2DIR, Copy2DIR, Mirror2DIR, Move2DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
)
from cbpf.ir.primitives2d.profile import Entity2DIR
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis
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
    chain = PathIR(
        (PathVertexIR((0, 0)), PathVertexIR((2, 0))),
        (LineSegmentIR("edge"),),
        closed=False,
    )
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
    path = PathIR(
        (PathVertexIR((0, 0)), PathVertexIR((2, 0))),
        (LineSegmentIR("edge"),),
        closed=False,
    )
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


def test_entity_geometry_preserves_open_path_without_inventing_positions():
    """Given: A planar Boolean result and an open path.
    When: Ask for a single entity and then move each expression.
    Then: Expose the original open path but do not infer unsupported positions.
    """
    result = Boolean2DIR("cut", Circle2DIR(20), Circle2DIR(4))
    path = PathIR(
        (PathVertexIR((0, 0)), PathVertexIR((2, 0))),
        (LineSegmentIR("edge"),),
        closed=False,
    )
    assert result.entity_geometry() is None
    assert path.entity_geometry() is path
    for expression in (result, path):
        assert Move2DIR(expression, (2, 3)).entity_geometry() is None


def test_contour_copy_and_mirror_retain_original_operations():
    """Given: A symbolic closed arc contour with a relative move.
    When: Copy and mirror the moved contour.
    Then: Retain the source, separate copy history and symbolic reflection.
    """
    width = ParameterIR("width_mm", LiteralIR(10), "mm")
    original = PathIR(
        (PathVertexIR((0, 0), "a"), PathVertexIR((width, 0), "b")),
        (ArcThroughSegmentIR("arc", (5, 5)), LineSegmentIR("closing")),
        (2, 0),
    )
    moved = Move2DIR(original, (width, 3))
    duplicate = Copy2DIR(moved)
    mirror = Mirror2DIR(duplicate, Axis.Y)
    before = mirror.to_dict()

    assert duplicate.operands().by_role("source")[0] is moved
    assert mirror.operands().by_role("source")[0] is duplicate
    assert mirror.operands().by_role("axis")[0] is Axis.Y
    assert duplicate.operations[0] is duplicate
    assert len(duplicate.operations) == 1
    assert mirror.operations[0] is duplicate
    assert mirror.operations[1] is mirror
    assert moved.operations[0] is moved
    assert moved.source is original

    copied = duplicate.entity_geometry()
    reflected = mirror.entity_geometry()
    assert copied is not original
    assert tuple(map(scalar_value, copied.position)) == (12, 3)
    assert tuple(map(scalar_value, reflected.position)) == (-12, 3)
    assert scalar_value(reflected.vertices[1].point[0]) == -10
    assert original.vertices[1].point[0] is width
    assert isinstance(reflected.segments[0], ArcThroughSegmentIR)
    assert reflected.segments[0].through == (-5, 5)
    assert reflected.segment_names() == original.segment_names()
    assert original.position == (2, 0)
    assert mirror.to_dict() == before
    assert before == {
        "type": "mirror2d",
        "source": {"type": "copy2d", "source": moved.to_dict()},
        "axis": "Y",
    }


def test_contour_operations_keep_existing_scope():
    """Given: A circle and a closed contour.
    When: Request unsupported copy or mirror operations.
    Then: Refuse the new capability and the nonplanar axis.
    """
    circle = Circle2DIR(20)
    contour = PathIR(
        (
            PathVertexIR((0, 0), "a"),
            PathVertexIR((2, 0), "b"),
            PathVertexIR((0, 2), "c"),
        ),
        (LineSegmentIR("ab"), LineSegmentIR("bc"), LineSegmentIR("ca")),
    )
    for operation in (
        lambda: Copy2DIR(circle),
        lambda: Mirror2DIR(circle, Axis.X),
        lambda: Mirror2DIR(contour, Axis.Z),
    ):
        with pytest.raises(ForgeError) as caught:
            operation()
        assert caught.value.code == "INVALID_CONTOUR"
