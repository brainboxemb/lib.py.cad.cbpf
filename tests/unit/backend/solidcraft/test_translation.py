"""Backend translation contracts with direct neutral IR inputs."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands import BoxCommand, Command
from cbpf.backend.solidcraft.translators import SketchTranslator
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.backend.solidcraft.translators.primitives3d.box import BoxTranslator
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import (
    BooleanIR,
    BoxIR,
    Circle2DIR,
    ModelIR,
    Move3DIR,
    Position3DIR,
    Rectangle2DIR,
    Shape3DIR,
    SketchIR,
)
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.profile import Copy2DIR, Mirror2DIR, Move2DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.primitives2d.path import (
    ArcThroughSegmentIR,
    LineSegmentIR,
    PathIR,
    PathVertexIR,
)
from cbpf.ir.scalar import LiteralIR, scalar_value
from cbpf.ir.shape import BodyCopyIR
from cbpf.ir.sketch_pattern import CircularPatternIR, LocalSourceIR, SketchMirrorIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Plane


@pytest.mark.parametrize(
    ("dimensions", "corner"),
    [((60, 40, 10), (-30, -20, -5)), ((7, 3, 5), (-3.5, -1.5, -2.5))],
)
@pytest.mark.verifies(
    "VER-SC-BOX-LITERAL-PLACEMENT", id="TEST-SC-BOX-LITERAL-PLACEMENT"
)
def test_box_translation(dimensions, corner) -> None:
    """Translate a centered primitive independently of public authoring.

    Given: Neutral BoxIR dimensions and their independently calculated corner.
    When: The SolidCraft shape translator creates a command plan.
    Then: Both root and shape translation yield the exact expected BoxCommand.
    """
    ir = Shape3DIR(BoxIR(*dimensions))
    translator = ShapeTranslator()
    commands = translator.translate(ModelIR((ir,)))
    assert [step.command for step in commands] == [
        BoxCommand(*dimensions, corner, "Box")
    ]
    assert translator.translate_shape(ir) == commands


def test_nested_placement() -> None:
    """Keep left- and right-associated union histories distinct.

    Given: Three positioned box intents, two association orders and an X move.
    When: Each explicit IR tree is translated.
    Then: The ordered new/join targets, corners and final bound move are exact.
    """
    a = Shape3DIR(BoxIR(30, 30, 5))
    b = Shape3DIR(BoxIR(20, 20, 8), position=(0, 0, 6.5))
    c = Shape3DIR(BoxIR(10, 10, 5), position=(0, 0, 13))
    left_join = Shape3DIR(BooleanIR(Shape3DIR(BooleanIR(a, b)), c))
    right_join = Shape3DIR(BooleanIR(a, Shape3DIR(BooleanIR(b, c))))

    translator = ShapeTranslator()
    left = translator.translate_shape(Shape3DIR(Move3DIR(left_join, (2, 0, 0))))
    right = translator.translate_shape(Shape3DIR(Move3DIR(right_join, (2, 0, 0))))
    for commands in (left, right):
        assert [step.command.operation for step in commands[:3]] == [
            "new",
            "join",
            "join",
        ]
        assert [step.command.body_name for step in commands[:3]] == ["Box", None, None]
        assert [step.target for step in commands] == [None, 0, 1, 2]
    assert [step.command.length for step in left[:3]] == [30, 20, 10]
    assert [step.command.length for step in right[:3]] == [20, 10, 30]
    assert [step.command.corner for step in right[:3]] == [
        (-10, -10, 2.5),
        (-5, -5, 10.5),
        (-15, -15, -2.5),
    ]

    assert right[-1].bind(["A", "A", "A"]).to_dict() == {
        "command": "solid.move",
        "params": {"bodies": ["A"], "translate": [2, 0, 0]},
    }


def test_repeated_body_moves_preserve_history() -> None:
    """Retain two sequential feature transformations.

    Given: A union followed by X=2 and Y=3 relative moves.
    When: The adapter translates the typed history.
    Then: Two separately bound native moves preserve order and offsets.
    """
    a, b = Shape3DIR(BoxIR(30, 30, 5)), Shape3DIR(BoxIR(20, 20, 5))
    joined = Shape3DIR(BooleanIR(a, b))
    moved_x = Shape3DIR(Move3DIR(joined, (2, 0, 0)))
    moved_y = Shape3DIR(Move3DIR(moved_x, (0, 3, 0)))

    plan = ShapeTranslator().translate_shape(moved_y)
    assert [step.target for step in plan] == [None, 0, 1, 2]
    assert plan[2].bind(["Actual", "Actual"]).to_dict()["params"] == {
        "bodies": ["Actual"],
        "translate": [2, 0, 0],
    }
    assert plan[3].bind(["Actual", "Actual", "Actual"]).to_dict()["params"] == {
        "bodies": ["Actual"],
        "translate": [0, 3, 0],
    }


def test_two_composite_unions_are_not_flattened() -> None:
    """Preserve two independent material histories before joining them.

    Given: Two nested unions of different box pairs.
    When: The backend translates their final union.
    Then: Two new roots and three joins bind the correct target/tool indices.
    """
    a, b, c, d = (Shape3DIR(BoxIR(n, n, n)) for n in (30, 20, 10, 5))
    left, right = Shape3DIR(BooleanIR(a, b)), Shape3DIR(BooleanIR(c, d))
    intent = Shape3DIR(BooleanIR(left, right))

    plan = ShapeTranslator().translate_shape(intent)
    assert [step.command.operation for step in plan] == [
        "new",
        "join",
        "new",
        "join",
        "join",
    ]
    assert [(step.target, step.tool) for step in plan] == [
        (None, None),
        (0, None),
        (None, None),
        (2, None),
        (1, 3),
    ]


def test_plan_multiple_objects() -> None:
    """Avoid implicit union between independent roots.

    Given: Two equal box intents in one neutral model.
    When: The translator plans the model.
    Then: Two distinct named roots exist without target relationships.
    """
    box = Shape3DIR(BoxIR(1, 2, 3))
    plan, roots = ShapeTranslator().plan_model(ModelIR((box, box)))
    assert roots == (0, 1)
    assert [step.command.body_name for step in plan] == ["Box", "Box2"]
    assert all(step.target is None for step in plan)


def test_composite_tool_is_not_flattened() -> None:
    """Intersect with the composite tool, not its individual operands.

    Given: A target box and a union of two displaced tool boxes.
    When: The adapter translates the intersection.
    Then: The final combine intersects A with the observed joined tool B.
    """
    a = Shape3DIR(BoxIR(60, 40, 10))
    b = Shape3DIR(BoxIR(20, 20, 20), position=(-5, 0, 0))
    c = Shape3DIR(BoxIR(20, 20, 20), position=(5, 0, 0))
    tool = Shape3DIR(BooleanIR(b, c))
    intent = Shape3DIR(BooleanIR(a, tool, "intersect"))

    plan = ShapeTranslator().translate_shape(intent)
    assert [step.command.operation for step in plan] == [
        "new",
        "new",
        "join",
        "intersect",
    ]
    assert [(step.target, step.tool) for step in plan] == [
        (None, None),
        (None, None),
        (1, None),
        (0, 2),
    ]
    assert plan[-1].bind(["A", "B", "B"]).to_dict() == {
        "command": "solid.combine",
        "params": {
            "operation": "intersect",
            "target": "A",
            "tools": ["B"],
            "keep_tools": False,
        },
    }


def test_specialized_box_coordinate_convention() -> None:
    """Translate a box positioned away from the origin.

    Given: A 10 x 4 x 2 mm BoxIR centered at (3, 5, 7).
    When: Translate the primitive as a new body named Part.
    Then: The solid.box command uses corner (-2, 3, 6) and exact dimensions.
    """
    command = BoxTranslator().translate(BoxIR(10, 4, 2), (3, 5, 7), "new", "Part")
    assert command.to_dict() == {
        "command": "solid.box",
        "params": {
            "length": 10,
            "width": 4,
            "height": 2,
            "corner": [-2, 3, 6],
            "operation": "new",
            "body_name": "Part",
        },
    }


def test_sketch_translation_is_an_ordered_command_list() -> None:
    """Translate the two sketch entities in their authored order.

    Given: An XY sketch with a circle at (10, 5) and a 60 x 40 mm rectangle.
    When: Translate the sketch without running CAD.
    Then: The command list creates the sketch, circle and rectangle, then finishes.
    """
    sketch = SketchIR(
        "Plate", Plane.XY, (Circle2DIR(8, (10, 5)), Rectangle2DIR(60, 40))
    )
    plan = SketchTranslator().translate(sketch)
    assert isinstance(plan, list)
    assert all(isinstance(command, Command) for command in plan)
    assert [command.to_dict() for command in plan] == [
        {"command": "sketch.create", "params": {"name": "Plate", "plane": "XY"}},
        {
            "command": "sketch.circle.center",
            "params": {"center": [10, 5], "diameter": 8},
        },
        {
            "command": "sketch.rectangle.center",
            "params": {"center": [0, 0], "corner": [30, 20]},
        },
        {"command": "sketch.finish", "params": {}},
    ]


def test_literal_primitive_move_lowers_to_initial_placement() -> None:
    """Given: Two ordered literal moves of one original centered Box.
    When: Translate the retained Move history.
    Then: Emit one Box at the resolved position, not redundant native moves.
    """
    seed = Shape3DIR(BoxIR(10, 12, 8), position=(1, 2, 3))
    first = Shape3DIR(Move3DIR(seed, (4, 0, 0)))
    moved = Shape3DIR(Move3DIR(first, (0, -2, 5)))
    commands = ShapeTranslator().translate_shape(moved)
    assert [step.command for step in commands] == [
        BoxCommand(10, 12, 8, (0, -6, 4), "Box")
    ]
    assert moved.operations[-1] is moved.geometry
    assert moved.operations[0] is seed.geometry


def test_transformed_contour_extrusion_plan() -> None:
    """Given: A closed arc contour with Move, Copy and Mirror operations.
    When: Translate its standalone extrusion using neutral IR.
    Then: Preserve the transformed position and exact arc coordinates.
    """
    contour = PathIR(
        (PathVertexIR((0, 0), "a"), PathVertexIR((10, 0), "b")),
        (ArcThroughSegmentIR("arc", (5, 5)), LineSegmentIR("closing")),
    )
    moved = Move2DIR(contour, (12, 4))
    reflected = Mirror2DIR(Copy2DIR(moved), Axis.X)
    plan = ExtrudeTranslator().translate(ExtrudeIR(reflected, 5))
    entity = plan.sketch.entities[0]
    assert isinstance(entity, PathIR)
    assert entity.position == (12, -4)
    assert isinstance(entity.segments[0], ArcThroughSegmentIR)
    assert entity.segments[0].through == (5, -5)
    assert contour.position == (0, 0)


@pytest.mark.parametrize("operation", ["join", "cut", "intersect"])
def test_literal_moved_primitive_tool_keeps_direct_command(operation) -> None:
    """Given: A Box tool with two literal Move operations.
    When: Apply it to a Box receiver.
    Then: Emit the same direct tool command and retain the original IR.
    """
    base = Shape3DIR(BoxIR(30, 30, 10))
    seed = Shape3DIR(BoxIR(6, 8, 12))
    first = Shape3DIR(Move3DIR(seed, (4, 0, 0)))
    tool = Shape3DIR(Move3DIR(first, (0, 5, 0)))
    result = Shape3DIR(BooleanIR(base, tool, operation=operation))
    plan = ShapeTranslator().translate_shape(result)
    assert len(plan) == 2
    assert plan[0].command.operation == "new"
    assert plan[1].command.operation == operation
    assert plan[1].target == 0
    assert plan[1].tool is None
    assert plan[1].command.corner == (1, 1, -6)
    assert result.geometry.right is tool
    assert tool.operations[1] is first.geometry
    assert tool.operations[2] is tool.geometry


def test_moved_sketch_pattern_chain_keeps_same_command_plan() -> None:
    """Given: A circle with two retained moves and a chained pattern and mirror.
    When: Translate the retained and equivalent positioned sketch.
    Then: Keep the evaluated circle and both original local source addresses.
    """
    seed = Circle2DIR(8)
    moved = Move2DIR(Move2DIR(seed, (30, 0)), (0, 5))
    pattern = CircularPatternIR(
        LocalSourceIR("entity", 0), 3, (0, 0), 180, "start", False
    )
    mirror = SketchMirrorIR(LocalSourceIR("operation", 0), "X")
    sketch = SketchIR("Owner", Plane.XY, (moved,), (pattern, mirror))
    baseline = SketchIR("Owner", Plane.XY, (Circle2DIR(8, (30, 5)),), (pattern, mirror))
    translator = SketchTranslator()
    plan = translator.translate(sketch)
    assert plan == translator.translate(baseline)
    assert plan[1].to_dict()["params"]["center"] == [30, 5]
    assert sketch.operation_source(pattern) is moved
    assert sketch.operation_source(mirror) is pattern
    assert sketch.entity_source(0) is moved


def test_named_box_move_keeps_original_feature_binding() -> None:
    """Given: A named Box creation followed by two literal translations.
    When: Plan the exact authored history.
    Then: Bind the creation name to the Box and preserve the subsequent moves.
    """
    seed = Shape3DIR(BoxIR(20, 10, 4), feature_name="Blank")
    first = seed.translated(6, 0, 0)
    moved = first.translated(0, 3, 0)
    plan, roots = ShapeTranslator().plan_model(ModelIR((moved,)))
    assert roots == (2,)
    assert [step.target for step in plan] == [None, 0, 1]
    assert plan[0].command == BoxCommand(20, 10, 4, (-10, -5, -2), "Box")
    assert plan[0].named_feature == "Blank"
    assert plan[0].feature_target is seed
    assert plan[1].named_feature is None
    assert plan[2].named_feature is None
    assert plan[1].bind(["Box"]).to_dict()["params"]["translate"] == [6, 0, 0]
    assert plan[2].bind(["Box", "Box"]).to_dict()["params"]["translate"] == [0, 3, 0]


def test_absolute_primitive_target_uses_the_same_translation_plan() -> None:
    """Given: A bottom-anchored Box and a relative Move.
    When: Place its top at an explicit absolute target using neutral IR.
    Then: Retain the target, datum and source; create the same calculated Box.
    """
    seed = Shape3DIR(BoxIR(10, 12, 8), anchor=Anchor.BOTTOM)
    moved = Shape3DIR(Move3DIR(seed, (3, 4, 5)))
    operation = Position3DIR(moved, (10, 20, 30), Anchor.TOP)
    placed = Shape3DIR(operation)
    assert operation.source is moved
    assert operation.target == (10, 20, 30)
    assert operation.anchor is Anchor.TOP
    assert operation.displacement() == (7, 16, 17)
    assert placed.origin_position() == (10, 20, 22)
    assert placed.center_position() == (10, 20, 26)
    assert placed.operations.ordered() == (seed.geometry, moved.geometry, operation)
    assert operation.to_dict() == {
        "type": "position3d",
        "source": moved.to_dict(),
        "target": [10, 20, 30],
        "anchor": "top",
    }
    plan = ShapeTranslator().translate_shape(placed)
    expected = BoxCommand(10, 12, 8, (5, 14, 22), "Box")
    assert [step.command for step in plan] == [expected]


def test_absolute_composite_target_uses_existing_move_command() -> None:
    """Given: A composite with a nonzero inherited origin.
    When: Author an absolute target without a bounds anchor.
    Then: Preserve the original composite and lower the derived displacement.
    """
    base = Shape3DIR(BoxIR(20, 20, 4), position=(1, 2, 3))
    tool = Shape3DIR(BoxIR(10, 10, 6), position=(1, 2, 5))
    joined = Shape3DIR(BooleanIR(base, tool))
    operation = Position3DIR(joined, (10, 20, 30))
    placed = Shape3DIR(operation)
    assert operation.displacement() == (9, 18, 27)
    assert placed.origin_position() == (10, 20, 30)
    assert operation.operands().by_role("receiver")[0] is joined
    plan = ShapeTranslator().translate_shape(placed)
    assert plan == ShapeTranslator().translate_shape(
        Shape3DIR(Move3DIR(joined, (9, 18, 27)))
    )


def test_symbolic_absolute_target_preserves_parameter_and_command() -> None:
    """Given: A Box with a nonzero origin and an editable absolute X target.
    When: Translate its absolute placement.
    Then: Preserve the parameter and derive the existing Move command expression.
    """
    target = ParameterIR("target_mm", LiteralIR(15), "mm")
    seed = Shape3DIR(BoxIR(10, 12, 8), position=(3, 0, 0))
    operation = Position3DIR(seed, (target, 0, 0))
    placed = Shape3DIR(operation)
    model = ModelIR((placed,))
    assert model.parameters == (target,)
    assert operation.target[0] is target
    assert placed.origin_coordinates()[0] is target
    assert scalar_value(operation.displacement()[0]) == 12
    plan = ShapeTranslator().translate(model)
    assert len(plan) == 2
    translate = plan[1].bind(["Box"]).to_dict()["params"]["translate"]
    assert isinstance(translate[0], str)
    assert "target_mm" in translate[0]
    assert translate[1:] == [0, 0]


@pytest.mark.parametrize("named", [False, True])
def test_literal_placement_preserves_effective_presentation(named) -> None:
    """Given: An annotated Box with optional independently named creation.
    When: Move, replace one annotation and place the top at an absolute target.
    Then: Preserve the original material and color history and assign only the
          effective values to the final result.
    """
    original = MaterialIR("PETG", 1.27)
    updated = MaterialIR("PETG", 1.5)
    seed = Shape3DIR(
        BoxIR(20, 10, 4),
        feature_name="Blank" if named else None,
        material=original,
        appearance="#112233",
    )
    moved = replace(seed.translated(5, 0, 0), material=updated)
    result = moved.positioned(15, 0, 20, Anchor.TOP)
    commands, roots = ShapeTranslator().plan_model(ModelIR((result,)))
    assert roots == (2 if named else 0,)
    final = commands[-1]
    assert final.material is updated
    assert final.appearance == "#112233"
    assert final.presentation_sources == (id(moved), id(seed))
    if named:
        assert len(commands) == 3
        assert commands[0].feature_target is seed
        assert commands[0].named_feature == "Blank"
        assert all(step.material is None for step in commands[:-1])
        assert all(step.appearance is None for step in commands[:-1])
        assert final.bind(["Box", "Box"]).to_dict()["params"]["translate"] == [
            10,
            0,
            18,
        ]
    else:
        assert len(commands) == 1
        assert final.command == BoxCommand(20, 10, 4, (5, -5, 16), "Box")


def test_annotated_translation_preserves_independent_copy_source() -> None:
    """Given: A colored material source with an earlier independent copy.
    When: Move the original and change its material.
    Then: Keep the earlier assignment for the copy and the new final assignment.
    """
    original = MaterialIR("PETG", 1.27)
    updated = MaterialIR("Aluminum", 2.7)
    seed = Shape3DIR(
        BoxIR(10, 10, 4), name="Stock", material=original, appearance="#112233"
    )
    copy = Shape3DIR(BodyCopyIR(seed), name="Copy")
    result = replace(seed.translated(25, 0, 0), material=updated)
    commands, roots = ShapeTranslator().plan_model(ModelIR((result, copy)))
    assert roots == (2, 1)
    assert commands[0].material is original
    assert commands[0].appearance == "#112233"
    assert commands[1].target == 0
    assert commands[1].bind(["Stock"]).to_dict()["params"]["copy"] is True
    assert commands[2].material is updated
    assert commands[2].appearance == "#112233"


@pytest.mark.parametrize("operation", ["receiver", "tool", "symbolic", "composite"])
def test_annotated_placement_does_not_relax_other_continuation_rules(operation) -> None:
    """Given: A body annotated before an unsupported geometry continuation.
    When: Plan a Boolean, symbolic translation or composite translation.
    Then: Reject the unsupported use rather than dropping the annotation.
    """
    seed = Shape3DIR(BoxIR(20, 10, 4), appearance="#112233")
    moved = seed.translated(5, 0, 0)
    other = Shape3DIR(BoxIR(5, 5, 8))
    if operation == "receiver":
        result = Shape3DIR(BooleanIR(moved, other, "cut"))
    elif operation == "tool":
        result = Shape3DIR(BooleanIR(other, moved, "cut"))
    elif operation == "symbolic":
        parameter = ParameterIR("offset_mm", LiteralIR(10), "mm")
        result = moved.translated(parameter, 0, 0)
    else:
        composite = Shape3DIR(BooleanIR(other, other), appearance="#112233")
        result = composite.translated(5, 0, 0)
    with pytest.raises(ForgeError, match="Apply material and appearance"):
        ShapeTranslator().plan_model(ModelIR((result,)))
