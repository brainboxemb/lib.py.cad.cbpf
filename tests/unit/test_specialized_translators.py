from forge import Plane
from forge.backend.solidcraft.commands import Command
from forge.backend.solidcraft.translators import SketchTranslator
from forge.backend.solidcraft.translators.primitives3d.box import BoxTranslator
from forge.ir import BoxIR, Circle2DIR, Rectangle2DIR, SketchIR


def test_specialized_box_coordinate_convention() -> None:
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
