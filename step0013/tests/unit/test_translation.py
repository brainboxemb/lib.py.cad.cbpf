import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft.commands import BoxCommand
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("dimensions", "corner"),
    [((60, 40, 10), (-30, -20, -5)), ((7, 3, 5), (-3.5, -1.5, -2.5))],
)
def test_box_translation(dimensions, corner) -> None:
    ir = Box(*dimensions).to_ir()
    translator = ShapeTranslator()
    commands = translator.translate(ModelIR((ir,)))
    assert [step.command for step in commands] == [
        BoxCommand(*dimensions, corner, "Box")
    ]
    assert translator.translate_shape(ir) == commands


def test_nested_placement() -> None:
    a = Box(30, 30, 5)
    b = Box(20, 20, 8).move(z=6.5)
    c = Box(10, 10, 5).move(z=13)
    translator = ShapeTranslator()
    left = translator.translate_shape((a + b + c).move(x=2).to_ir())
    right = translator.translate_shape((a + (b + c)).move(x=2).to_ir())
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
    a, b = Box(30, 30, 5), Box(20, 20, 5)
    plan = ShapeTranslator().translate_shape((a + b).move(x=2).move(y=3).to_ir())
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
    a, b, c, d = (Box(n, n, n) for n in (30, 20, 10, 5))
    plan = ShapeTranslator().translate_shape(((a + b) + (c + d)).to_ir())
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
    box = ShapeIR(BoxIR(1, 2, 3))
    plan, roots = ShapeTranslator().plan_model(ModelIR((box, box)))
    assert roots == (0, 1)
    assert [step.command.body_name for step in plan] == ["Box", "Box2"]
    assert all(step.target is None for step in plan)


def test_composite_tool_is_not_flattened() -> None:
    a = Box(60, 40, 10)
    b = Box(20, 20, 20).move(x=-5)
    c = Box(20, 20, 20).move(x=5)
    plan = ShapeTranslator().translate_shape((a & (b + c)).to_ir())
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
