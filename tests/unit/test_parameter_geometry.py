from pathlib import Path

from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.backend.solidcraft.translators.parameters import translate_parameters
from cbpf.forge import Forge


def test_reachable_parameters_and_native_expressions(tmp_path: Path):
    script = tmp_path / "model.py"
    script.write_text(
        "from cbpf import Box, Parameter\n"
        "width_mm = 60\n"
        "wall_mm = 3\n"
        'inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)\n'
        "unused_mm = 10\n"
        "Box(inner_mm, 40, wall_mm)\n",
        encoding="utf-8",
    )
    model = Forge().load_file_model(script)
    assert [p.name for p in model.parameters] == ["width_mm", "wall_mm", "inner_mm"]
    assert [p.evaluate() for p in model.parameters] == [60, 3, 54]
    assert [p.unit for p in model.parameters] == ["mm", "mm", "mm"]
    commands = translate_parameters(model.parameters)
    assert commands[-1].to_dict() == {
        "command": "parameters.add",
        "params": {
            "name": "inner_mm",
            "expression": "(width_mm - (2 * wall_mm))",
            "unit": "mm",
        },
    }
    command = ShapeTranslator().translate(model)[0].command.to_dict()
    assert command["params"] == {
        "length": "inner_mm",
        "width": 40,
        "height": "wall_mm",
        "center": [0, 0, 0],
        "operation": "new",
        "body_name": "Box",
    }
