"""Shell intent and native target binding."""

import pytest

from forge import Box, Faces, ForgeError, Parameter
from forge.backend.solidcraft.commands.shell import ShellCommand
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.model import ModelIR


def test_shell_preserves_source_and_symbolic_thickness():
    source = Box(80, 50, 30, name="Tray")
    result = source.shell(Parameter("wall_mm", 2), open=[Faces.TOP, Faces.BOTTOM])
    model = ModelIR((result.to_ir(),))
    assert model.parameters[0].name == "wall_mm"
    assert result.to_ir().geometry.source is source.to_ir()
    plan = ShapeTranslator().translate(model)
    command = plan[-1].command
    assert isinstance(command, ShellCommand)
    bound = command.bind("Tray", None).bind_faces(("top", "bottom"))
    assert bound.to_dict()["params"]["thickness"] == "wall_mm"


@pytest.mark.parametrize("opening", [[], (), [Faces.TOP, Faces.TOP], "top"])
def test_invalid_shell_opening(opening):
    with pytest.raises(ForgeError):
        Box(80, 50, 30).shell(2, open=opening)


@pytest.mark.parametrize("thickness", [0, -1, True])
def test_invalid_shell_thickness(thickness):
    with pytest.raises(ForgeError):
        Box(80, 50, 30).shell(thickness)
